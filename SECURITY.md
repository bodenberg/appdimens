# 🔒 Security Policy

## Supported Versions

This **hub repository** mainly holds documentation. **Security-sensitive code ships in the library repositories** (included here as submodules). All of them are in production and receive security fixes on their current release line.

| Library | Supported |
| ------- | --------- |
| `appdimens-dynamic` 3.2.x (Android) | :white_check_mark: |
| `appdimens-sdps` / `appdimens-ssps` 3.2.x (Android XML) | :white_check_mark: |
| `appdimens-kmp` 3.2.x (Kotlin Multiplatform) | :white_check_mark: |
| `appdimens-ios` 3.2.x (Apple platforms) | :white_check_mark: |
| `appdimens-flutter` 3.2.x (`appdimens_flutter`) | :white_check_mark: |
| `appdimens-react-native` 3.2.x | :white_check_mark: |
| `appdimens-web` 3.2.x (`webdimens`, latest 3.2.1) | :white_check_mark: |
| `appdimens-games` 3.2.x, 3.3.x | :white_check_mark: |
| `appdimens-net-binding` 3.6.x (NuGet) | :white_check_mark: |
| `appdimens-qt`, `appdimens-gtk`, `appdimens-lvgl`, `appdimens-roku`, `appdimens-py` 3.2.x | :white_check_mark: |
| `appdimens-php`, `appdimens-rust`, `appdimens-harmonyos` 3.3.x · `appdimens-go` (`main`) | :white_check_mark: |
| `appdimens-skills` latest 0.x (npm, AI agent skills + CLI) · `appdimens-mcp` 0.1.x | :white_check_mark: |
| Older lines (1.x, 2.x, 3.0.x, 3.1.x) | :x: Please upgrade — see [DOCS/MIGRATION.md](DOCS/MIGRATION.md) |

## Reporting a Vulnerability

We take security vulnerabilities seriously. If you discover a security vulnerability in AppDimens, please report it to us as described below.

### How to Report

**Please do not report security vulnerabilities through public GitHub issues.**

Instead, please report them via our private contact channel.

- **Subject**: [SECURITY] AppDimens Vulnerability Report

### What to Include

Please include the following information in your report:

1. **Description**: A clear description of the vulnerability
2. **Steps to Reproduce**: Detailed steps to reproduce the issue
3. **Impact**: Potential impact of the vulnerability
4. **Affected Versions**: Which versions are affected
5. **Suggested Fix**: If you have suggestions for fixing the issue
6. **Contact Information**: Your contact information for follow-up

### What to Expect

- **Acknowledgment**: We will acknowledge receipt of your report within 48 hours
- **Initial Assessment**: We will provide an initial assessment within 72 hours
- **Regular Updates**: We will provide regular updates on our progress
- **Resolution**: We will work to resolve the issue as quickly as possible

### Disclosure Timeline

- **Immediate**: Acknowledge receipt of the report
- **72 hours**: Initial assessment and response
- **7 days**: Detailed analysis and impact assessment
- **30 days**: Fix development and testing
- **45 days**: Public disclosure (if applicable)

## Security Best Practices

### For Developers

When using AppDimens in your applications:

1. **Keep Updated**: Always use the latest version of AppDimens
2. **Review Dependencies**: Regularly review and update dependencies
3. **Secure Storage**: Don't store sensitive data in dimension calculations
4. **Input Validation**: Validate all inputs to dimension functions
5. **Error Handling**: Implement proper error handling for dimension calculations

### For Contributors

When contributing to AppDimens:

1. **Security Review**: All code changes undergo security review
2. **Dependency Management**: Keep dependencies up to date
3. **Input Validation**: Validate all inputs and handle edge cases
4. **Error Handling**: Implement proper error handling
5. **Testing**: Include security-focused tests

## Security Considerations

### Android

- **Permissions**: AppDimens doesn't require any special permissions
- **Data Storage**: No sensitive data is stored by the library
- **Network Access**: No network access is required
- **File System**: No file system access is required

### iOS

- **Permissions**: AppDimens doesn't require any special permissions
- **Data Storage**: No sensitive data is stored by the library
- **Network Access**: No network access is required
- **File System**: No file system access is required

## Known Security Issues

### None Currently Known

There are currently no known security vulnerabilities in AppDimens. If you discover one, please report it using the process described above.

## Security Updates

Security updates will be released as soon as possible after a vulnerability is discovered and fixed. Updates will be:

- **Patch Releases**: For critical security fixes
- **Minor Releases**: For important security improvements
- **Major Releases**: For significant security changes

## Security Contact

For security-related questions or concerns:

- **Contact**: private channel for security reports
- **Response Time**: Within 48 hours
- **Confidentiality**: All security reports are treated confidentially

## Acknowledgments

We appreciate the security researchers and community members who help keep AppDimens secure by responsibly reporting vulnerabilities.

## Legal

By reporting a security vulnerability, you agree to:

1. **Responsible Disclosure**: Not disclose the vulnerability publicly until we have had a chance to fix it
2. **Good Faith**: Report the vulnerability in good faith
3. **No Malicious Use**: Not use the vulnerability for malicious purposes
4. **Cooperation**: Cooperate with us in resolving the issue

## Disclaimer

This security policy is provided for informational purposes only. While we strive to keep AppDimens secure, we cannot guarantee that it is free from vulnerabilities. Users should implement appropriate security measures in their applications.

---

**Thank you for helping keep AppDimens secure!** 🛡️
