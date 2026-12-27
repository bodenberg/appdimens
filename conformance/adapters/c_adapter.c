/* Flat functions over appdimens.h + appdimens_custom.h, called by c_adapter.py. */
#define ADC_IMPLEMENTATION
#include "appdimens_custom.h"
#include <math.h>

static void metrics(ad_metrics *m, const double *s, double dpi) { /* s: width height smallestWidth density fontScale landscape multiWindow */
    ad_input in;
    ad_input_default(&in);
    in.width = (ad_real)s[0]; in.height = (ad_real)s[1]; in.smallest_width = (ad_real)s[2];
    in.density = (ad_real)s[3]; in.font_scale = (ad_real)s[4]; in.dpi = (ad_real)dpi;
    in.orientation = s[5] != 0 ? AD_ORIENT_LANDSCAPE : AD_ORIENT_PORTRAIT;
    in.multi_window = s[6] != 0;
    ad_metrics_init(m, &in);
}

static adc_screen screen(const double *s, int device) {
    adc_screen out = adc_screen_make(s[0], s[1], s[3], s[4], (adc_device)device);
    out.smallest_width = s[2];
    out.landscape = s[5] != 0;
    out.multi_window = s[6] != 0;
    return out;
}

double cf_factor(const double *s, int strategy, int qualifier, int inverter, int ignore, int ar, int has_k, double k) {
    ad_metrics m;
    metrics(&m, s, 0);
    return has_k ? ad_compute_factor_k(&m, (ad_strategy)strategy, (ad_qualifier)qualifier, (ad_inverter)inverter, ignore, ar, (ad_real)k)
                 : ad_compute_factor(&m, (ad_strategy)strategy, (ad_qualifier)qualifier, (ad_inverter)inverter, ignore, ar);
}

double cf_name(const double *s, const char *name, double base) { /* the token parser, which every binding uses */
    ad_metrics m;
    ad_token t;
    metrics(&m, s, 0);
    return ad_parse_token(name, &t) ? ad_token_resolve(&m, &t, (ad_real)base) : NAN;
}

double cf_size(const double *s, int strategy, int kind, int px, double base) {
    ad_metrics m;
    metrics(&m, s, 0);
    return ad_resolve(&m, (ad_strategy)strategy, 0, (ad_kind)kind, px, (ad_real)base);
}

double cf_space(const double *s, int qualifier, double percent) {
    ad_metrics m;
    metrics(&m, s, 0);
    return qualifier == AD_Q_HEIGHT ? ad_space_h(&m, (ad_real)percent)
         : qualifier == AD_Q_WIDTH ? ad_space_w(&m, (ad_real)percent) : ad_space_sw(&m, (ad_real)percent);
}

double cf_unit(const double *s, double ppi, int unit, int to, double value) { /* unit: mm cm inch · to: dp px sp */
    typedef ad_real (*convert)(const ad_metrics *, ad_real);
    static const convert table[3][3] = {{ad_mm, ad_mm_px, ad_mm_sp}, {ad_cm, ad_cm_px, ad_cm_sp}, {ad_inch, ad_inch_px, ad_inch_sp}};
    ad_metrics m;
    metrics(&m, s, ppi);
    return table[unit][to](&m, (ad_real)value);
}
double cf_radius(double value, int circumference) {
    return circumference ? ad_radius_from_circumference((ad_real)value) : ad_radius_from_diameter((ad_real)value);
}

static int fits(ad_real v, void *limit) { return v <= *(ad_real *)limit; }
double cf_resize(double lo, double hi, double step, double limit) {
    ad_real l = (ad_real)limit, out;
    ad_resize_search((ad_real)lo, (ad_real)hi, (ad_real)step, fits, &l, &out);
    return out;
}
int cf_resize_steps(double lo, double hi, double step, double *ends) {
    const ad_resize_range r = ad_resize_steps((ad_real)lo, (ad_real)hi, (ad_real)step);
    ends[0] = ad_resize_at(&r, 0);
    ends[1] = ad_resize_at(&r, r.count - 1);
    return r.count;
}

int cf_load(const char *json) {
    char err[256];
    return adc_load_json(json, err, sizeof err);
}
void cf_reset(void) { adc_reset(); }

/* id != NULL: a loaded strategy; otherwise a text formula. out: factor, dp, spDp. Returns the applied rules, -1 on error. */
long cf_custom(const char *id, const char *formula, const double *s, int device, double base, double *out) {
    char err[256];
    const adc_strategy *strategy = id ? adc_get(id) : adc_formula(formula, err, sizeof err);
    adc_screen scr = screen(s, device);
    adc_resolved r;
    if (!strategy) return -1;
    adc_resolve(strategy, &scr, &r);
    out[0] = r.factor;
    out[1] = adc_scale(&r, base);
    out[2] = adc_scale_sp_dp(&r, base);
    return (long)r.applied_rules;
}
const char *cf_rule(const char *id, unsigned i) { return adc_rule_name(adc_get(id), i); }
