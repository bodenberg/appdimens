package com.appdimens.dynamic.custom

import android.app.Activity
import android.content.res.Configuration
import com.appdimens.dynamic.common.DpQualifier
import com.appdimens.dynamic.common.Inverter
import com.appdimens.dynamic.core.DimenCache
import com.appdimens.dynamic.core.DimenMetrics
import com.appdimens.dynamic.core.ResizeRangePx
import com.appdimens.dynamic.core.literalPercentOfScreenDp
import java.io.File
import kotlin.math.roundToInt

/** Answers every request of in.json with the reference code. See generate.py. */

private typealias Obj = Map<*, *>
private typealias Kernel = (Float, Configuration, DpQualifier, Inverter, Boolean, Boolean, Float?, android.content.Context?) -> Float

private val kernels: Map<String, Kernel> = mapOf(
    "scaled" to ::calculateScaledDpCompose, "auto" to ::calculateAutoDpCompose, "percent" to ::calculatePercentDpCompose,
    "power" to ::calculatePowerDpCompose, "fluid" to ::calculateFluidDpCompose,
    "interpolated" to ::calculateInterpolatedDpCompose, "logarithmic" to ::calculateLogarithmicDpCompose,
    "diagonal" to ::calculateDiagonalDpCompose, "perimeter" to ::calculatePerimeterDpCompose, "fit" to ::calculateFitDpCompose,
    "fill" to ::calculateFillDpCompose, "density" to ::calculateDensityDpCompose,
)

private fun Obj.f(k: String) = (this[k] as Number).toFloat()
private fun Obj.b(k: String) = this[k] as Boolean
private fun Obj.s(k: String) = this[k] as String
private fun Obj.o(k: String) = this[k] as Obj

/** The window fields are Float here, see generate.py. */
private fun configuration(s: Obj) = Configuration().apply {
    screenWidthDp = s.f("width")
    screenHeightDp = s.f("height")
    smallestScreenWidthDp = s.f("smallestWidth")
    densityDpi = (s.f("density") * 160).roundToInt()
    fontScale = s.f("fontScale")
    orientation = if (s.b("landscape")) Configuration.ORIENTATION_LANDSCAPE else Configuration.ORIENTATION_PORTRAIT
}

private fun kernel(name: String, base: Float, s: Obj, q: DpQualifier, i: Inverter, ignore: Boolean, ar: Boolean, k: Float?): Float {
    val cfg = configuration(s)
    val multi = s.b("multiWindow")
    DimenCache.currentMetrics = DimenMetrics.from(cfg, multi)
    return kernels.getValue(name)(base, cfg, q, i, ignore, ar, k, Activity(multi))
}

private fun snapshot(s: Obj) = ScreenSnapshot(
    s.f("width"), s.f("height"), s.f("smallestWidth"), s.f("density"), s.f("fontScale"),
    s.b("landscape"), s.b("multiWindow"), DeviceClass.fromJson(s.s("device")),
)

private val documents = HashMap<String, Map<String, ScalingStrategy>>()

private fun physicalDp(c: Obj): Double {
    val v = c.f("value").toDouble()
    val inches = when (c.s("unit")) { "dp" -> return v; "mm" -> v / 25.4; "cm" -> v / 2.54; else -> v }
    return inches * c.f("ppi") / c.f("density")
}

private fun value(v: Float) = if (v.isFinite()) "{\"value\":$v}" else "{\"nonFinite\":true}"

private fun answer(op: String, c: Obj): String = when (op) {
    "factor" -> value(kernel(c.s("strategy"), 1f, c.o("screen"), DpQualifier.valueOf(c.s("qualifier")), Inverter.valueOf(c.s("inverter")),
        c.b("ignoreMultiWindow"), c.b("aspectRatio"), (c["sensitivity"] as Number?)?.toFloat()))
    // generate.py adds the qualifier and inverter that the declaration of this name passes.
    "name" -> value(kernel(c.s("strategy"), c.f("base"), c.o("screen"), DpQualifier.valueOf(c.s("qualifier")), Inverter.valueOf(c.s("inverter")),
        c.b("ignoreMultiWindow"), c.b("aspectRatio"), null))
    "size" -> {
        val s = c.o("screen")
        val dp = kernel(c.s("strategy"), c.f("base"), s, DpQualifier.SMALL_WIDTH, Inverter.DEFAULT, false, false, null)
        val text = if (c.s("kind") == "sp") dp * s.f("fontScale") else dp
        value(if (c.b("px")) text * s.f("density") else text)
    }
    "space" -> value(literalPercentOfScreenDp(c.f("percent"), DpQualifier.valueOf(c.s("axis")), configuration(c.o("screen")), false))
    // android.util.TypedValue: mm -> value * xdpi * (1 / 25.4), in -> value * xdpi.
    "unit" -> value((physicalDp(c) * when (c.s("to")) { "px" -> c.f("density").toDouble(); "sp" -> 1.0 / c.f("fontScale"); else -> 1.0 }).toFloat())
    "radius" -> value((physicalDp(c) / if (c.s("from") == "circumference") 2 * Math.PI else 2.0).toFloat())
    "resize" -> {
        val limit = c.f("limit")
        value(ResizeRangePx(c.f("min"), c.f("max"), c.f("step")).resolveFitting { it <= limit })
    }
    "resizeSteps" -> {
        val steps = ResizeRangePx(c.f("min"), c.f("max"), c.f("step")).steps
        "{\"count\":${steps.size},\"first\":${steps.first()},\"last\":${steps.last()}}"
    }
    "expression" -> try {
        value(scalingFormula(c.s("formula")).resolve(snapshot(c.o("screen"))).scale(c.f("base")))
    } catch (e: IllegalArgumentException) {
        "{\"error\":true}"
    }
    "document" -> try {
        ScalingStrategies.ids.forEach(ScalingStrategies::unregister)
        ScalingStrategies.loadJson(c.s("document"))
        "{\"accepted\":true}"
    } catch (e: IllegalArgumentException) {
        "{\"accepted\":false}"
    }
    "custom" -> {
        val text = c.s("document")
        val strategy = documents.getOrPut(text) { ScalingStrategyJson.decode(text).strategies }.getValue(c.s("strategy"))
        val r = strategy.resolve(snapshot(c.o("screen")))
        val base = c.f("base")
        val rules = r.appliedRules.joinToString(",") { "\"$it\"" }
        "{\"factor\":${r.factor},\"dp\":${r.scale(base)},\"spDp\":${r.scaleSpDp(base)},\"rules\":[$rules]}"
    }
    else -> error(op)
}

fun main(args: Array<String>) {
    val requests = MiniJson(File(args[0]).readText()).parse() as List<*>
    File(args[1]).bufferedWriter().use { out ->
        for (r in requests) {
            r as Obj
            out.write(answer(r.s("op"), r.o("in")))
            out.write("\n")
        }
    }
}
