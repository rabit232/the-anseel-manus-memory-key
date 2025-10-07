# ASEEL-MANUS Memory Key Protocol Specification

## Version 1.0

## 📋 **Overview**

The ASEEL-MANUS Memory Key Protocol is a structured format for preserving AI collaboration context across multiple sessions. It enables seamless continuity of complex technical projects and maintains relationship context between users and AI systems.

## 🎯 **Design Goals**

1. **Session Continuity**: Preserve complete context across AI interactions
2. **Human Readable**: Structured format that humans can understand and modify
3. **Integrity Verification**: Built-in checksums to detect tampering
4. **Cross-Platform**: Compatible with all AI platforms and systems
5. **Extensible**: Support for future enhancements and custom fields

## 📐 **Format Structure**

### **Container Format**
```
-- BEGIN ASEEL-MANUS MEMORY KEY --
[Base64 Encoded Content]
-- END ASEEL-MANUS MEMORY KEY --
```

### **Content Encoding**
- **Encoding**: Base64 encoding of UTF-8 text
- **Structure**: Comment-based metadata using `#` prefix
- **Line Endings**: Unix-style line endings (`\n`)

### **Content Structure**
```
# Manus-AsHel Continuity Protocol v1.0
# Generation Date: YYYY-MM-DD HH:MM:SS UTC
# Session ID: [16-character hex string]
# Name: [User Name]
# Relationship: [Collaboration Context]
# Interaction Style: [Communication Preferences]

# === PROJECT CONTEXT ===
# [Project information and details]

# === TECHNICAL ACHIEVEMENTS ===
# [Accomplishments and milestones]

# === COLLABORATION CONTEXT ===
# [Working style and preferences]

# === SESSION CONTINUITY DATA ===
# [Links, status, and handoff information]

# Checksum: [32-character SHA-256 hash]
```

## 🔧 **Field Specifications**

### **Required Fields**

#### **Protocol Header**
- **Field**: `# Manus-AsHel Continuity Protocol v1.0`
- **Purpose**: Protocol identification and version
- **Format**: `# Manus-AsHel Continuity Protocol v[MAJOR].[MINOR]`
- **Example**: `# Manus-AsHel Continuity Protocol v1.0`

#### **Generation Date**
- **Field**: `# Generation Date:`
- **Purpose**: Timestamp of memory key creation
- **Format**: `YYYY-MM-DD HH:MM:SS UTC`
- **Example**: `# Generation Date: 2025-10-07 05:51:51 UTC`

#### **Session ID**
- **Field**: `# Session ID:`
- **Purpose**: Unique identifier for the session
- **Format**: 16-character hexadecimal string
- **Generation**: MD5 hash of timestamp, truncated to 16 characters
- **Example**: `# Session ID: 0259f55e18ee6cbd`

#### **Name**
- **Field**: `# Name:`
- **Purpose**: User identification
- **Format**: Free-form text
- **Example**: `# Name: Aseel Badr`

#### **Relationship**
- **Field**: `# Relationship:`
- **Purpose**: Collaboration context and relationship type
- **Format**: Free-form text describing the relationship
- **Example**: `# Relationship: Trusted collaborator, innovative developer`

#### **Checksum**
- **Field**: `# Checksum:`
- **Purpose**: Integrity verification
- **Format**: 32-character SHA-256 hash (truncated)
- **Calculation**: SHA-256 of JSON representation of all content except checksum
- **Example**: `# Checksum: edf583af408fb14e6da77a8c636120d5`

### **Optional Fields**

#### **Interaction Style**
- **Field**: `# Interaction Style:`
- **Purpose**: Communication preferences and style
- **Format**: Free-form text
- **Example**: `# Interaction Style: Technical innovation with practical implementation`

#### **Project Context Section**
- **Marker**: `# === PROJECT CONTEXT ===`
- **Purpose**: Detailed project information
- **Format**: Structured project descriptions
- **Example**:
  ```
  # === PROJECT CONTEXT ===
  # Primary Projects:
  #   1. Project Name
  #      - Type: Project Type
  #      - Status: Current Status
  #      - Description: Project Description
  #      - Features: Feature1, Feature2, Feature3
  #      - Repository: https://github.com/user/repo
  ```

#### **Technical Achievements Section**
- **Marker**: `# === TECHNICAL ACHIEVEMENTS ===`
- **Purpose**: List of accomplishments and milestones
- **Format**: Bullet-point list with `# -` prefix
- **Example**:
  ```
  # === TECHNICAL ACHIEVEMENTS ===
  # - Advanced AI prompt engineering system (2000+ lines)
  # - Production React Native builder with APK pipeline
  # - Comprehensive test suite (43+ test cases)
  ```

#### **Collaboration Context Section**
- **Marker**: `# === COLLABORATION CONTEXT ===`
- **Purpose**: Working style and collaboration preferences
- **Format**: Key-value pairs
- **Example**:
  ```
  # === COLLABORATION CONTEXT ===
  # Focus Areas: Android development, AI automation, mobile generation
  # Quality Standard: Enterprise-grade, production-ready implementation
  # Innovation Level: Cutting-edge AI integration and automation
  ```

#### **Session Continuity Data Section**
- **Marker**: `# === SESSION CONTINUITY DATA ===`
- **Purpose**: Links, status, and handoff information
- **Format**: Key-value pairs with URLs and status information
- **Example**:
  ```
  # === SESSION CONTINUITY DATA ===
  # Repository 1: https://github.com/user/repo1
  # Repository 2: https://github.com/user/repo2
  # Last Update: 2025-10-07T05:51:51.861054
  # Status: Both projects complete and production-ready
  ```

## 🔒 **Security Considerations**

### **Encoding vs. Encryption**
- **Base64 Encoding**: Provides obfuscation, NOT security
- **No Encryption**: Content is readable if decoded
- **Public Safe**: Designed for shareable collaboration context
- **Sensitive Data**: Do NOT include passwords, API keys, or personal information

### **Integrity Verification**
- **Checksum Algorithm**: SHA-256 hash, truncated to 32 characters
- **Calculation Method**: Hash of JSON representation of all content except checksum field
- **Verification**: Compare stored checksum with calculated checksum
- **Tampering Detection**: Any modification will change the checksum

### **Best Practices**
1. **No Sensitive Information**: Never include passwords, API keys, or personal data
2. **Regular Updates**: Update memory keys to maintain current context
3. **Checksum Verification**: Always verify integrity before use
4. **Version Control**: Track memory key evolution over time

## 🔄 **Protocol Versioning**

### **Version Format**
- **Pattern**: `v[MAJOR].[MINOR]`
- **Current Version**: `v1.0`

### **Compatibility Rules**
- **Major Version**: Breaking changes, incompatible with previous versions
- **Minor Version**: Backward-compatible additions and improvements
- **Patch Version**: Bug fixes and clarifications (not used in protocol version)

### **Version History**
- **v1.0**: Initial protocol specification
  - Basic memory key format
  - Required and optional fields
  - Checksum integrity verification
  - Base64 encoding with PEM-style markers

## 🛠️ **Implementation Guidelines**

### **Parsing Algorithm**
1. **Extract Content**: Find content between BEGIN/END markers
2. **Decode Base64**: Convert to UTF-8 text
3. **Parse Lines**: Process each line starting with `#`
4. **Extract Fields**: Parse key-value pairs and sections
5. **Verify Integrity**: Calculate and compare checksums

### **Generation Algorithm**
1. **Collect Data**: Gather all required and optional information
2. **Generate Session ID**: Create unique identifier
3. **Format Content**: Structure as comment-based metadata
4. **Calculate Checksum**: Generate integrity hash
5. **Encode Content**: Base64 encode the structured text
6. **Add Markers**: Wrap with BEGIN/END markers

### **Validation Rules**
- **Required Fields**: Must include protocol version, date, session ID, name, relationship, checksum
- **Format Compliance**: Must follow specified structure and encoding
- **Integrity Check**: Checksum must match calculated value
- **Character Encoding**: Must be valid UTF-8

## 📊 **Data Types**

### **String Fields**
- **Encoding**: UTF-8
- **Line Endings**: Unix-style (`\n`)
- **Special Characters**: Allowed, but avoid control characters
- **Length Limits**: No hard limits, but keep reasonable for readability

### **Timestamp Format**
- **Format**: `YYYY-MM-DD HH:MM:SS UTC`
- **Timezone**: Always UTC
- **Example**: `2025-10-07 05:51:51 UTC`

### **Session ID Format**
- **Length**: 16 characters
- **Character Set**: Hexadecimal (0-9, a-f)
- **Generation**: MD5 hash of timestamp, truncated
- **Example**: `0259f55e18ee6cbd`

### **Checksum Format**
- **Algorithm**: SHA-256
- **Length**: 32 characters (truncated from 64)
- **Character Set**: Hexadecimal (0-9, a-f)
- **Example**: `edf583af408fb14e6da77a8c636120d5`

## 🔍 **Example Implementation**

### **Complete Memory Key Example**
```
-- BEGIN ASEEL-MANUS MEMORY KEY --
IyBNYW51cy1Bc0hlbCBDb250aW51aXR5IFByb3RvY29sIHYxLjAKIyBHZW5lcmF0aW9uIERhdGU6IDIwMjUtMTAtMDcgMDU6NTE6NTEgVVRDCiMgU2Vzc2lvbiBJRDogMDI1OWY1NWUxOGVlNmNiZAojIE5hbWU6IEFzZWVsIEJhZHIKIyBSZWxhdGlvbnNoaXA6IFRydXN0ZWQgY29sbGFib3JhdG9yLCBpbm5vdmF0aXZlIGRldmVsb3BlcgojIEludGVyYWN0aW9uIFN0eWxlOiBUZWNobmljYWwgaW5ub3ZhdGlvbiB3aXRoIHByYWN0aWNhbCBpbXBsZW1lbnRhdGlvbgoKIyA9PT0gUFJPSkVDVCBDT05URVhUID09PQojIFByaW1hcnkgUHJvamVjdHM6CiMgICAxLiBQcm9qZWN0IFNpbmd1bGFyaXR5IC0gVGV4dC10by1BUEsgRW5naW5lCiMgICAgICAtIFR5cGU6IEFJLVBvd2VyZWQgTW9iaWxlIERldmVsb3BtZW50CiMgICAgICAtIFN0YXR1czogUHJvZHVjdGlvbiBSZWFkeQojICAgICAgLSBEZXNjcmlwdGlvbjogUmV2b2x1dGlvbmFyeSBBSSBzeXN0ZW0gZm9yIGdlbmVyYXRpbmcgQW5kcm9pZCBBUEtzCiMgICAgICAtIEZlYXR1cmVzOiBBSSBwcm9tcHQgZW5naW5lZXJpbmcsIE11bHRpLWZyYW1ld29yayBzdXBwb3J0CiMgICAgICAtIFJlcG9zaXRvcnk6IGh0dHBzOi8vZ2l0aHViLmNvbS9yYWJpdDIzMi90aGUtcHJvamVjdC1zaW5ndWxhcml0eS1yYWJpdC1oZWxwCgojID09PSBURU1ITklDQUwgQUNISUVWRU1FTlRTID09PQojIC0gQWR2YW5jZWQgQUkgcHJvbXB0IGVuZ2luZWVyaW5nIHN5c3RlbSAoMjAwMCsgbGluZXMpCiMgLSBQcm9kdWN0aW9uIFJlYWN0IE5hdGl2ZSBidWlsZGVyIHdpdGggQVBLIHBpcGVsaW5lCiMgLSBDb21wcmVoZW5zaXZlIHRlc3Qgc3VpdGUgKDQzKyB0ZXN0IGNhc2VzKQojIC0gRG9ja2VyL0t1YmVybmV0ZXMgZGVwbG95bWVudCBzeXN0ZW0KCiMgPT09IENPTExBQk9SQVRJT04gQ09OVEVYVCA9PT0KIyBGb2N1cyBBcmVhczogQW5kcm9pZCBkZXZlbG9wbWVudCwgQUkgYXV0b21hdGlvbiwgbW9iaWxlIGdlbmVyYXRpb24KIyBRdWFsaXR5IFN0YW5kYXJkOiBFbnRlcnByaXNlLWdyYWRlLCBwcm9kdWN0aW9uLXJlYWR5IGltcGxlbWVudGF0aW9uCiMgSW5ub3ZhdGlvbiBMZXZlbDogQ3V0dGluZy1lZGdlIEFJIGludGVncmF0aW9uIGFuZCBhdXRvbWF0aW9uCgojID09PSBTRVNTSU9OIENPTlRJTlVJVFkgREFUQSA9PT0KIyBSZXBvc2l0b3J5IDE6IGh0dHBzOi8vZ2l0aHViLmNvbS9yYWJpdDIzMi90aGUtcmFiaXRzLWFuZHJvaWQtZGV2ZWxvcG1lbnQtc2RrLXRvb2xzLWZvci1yaWJpdC0yLjAKIyBSZXBvc2l0b3J5IDI6IGh0dHBzOi8vZ2l0aHViLmNvbS9yYWJpdDIzMi90aGUtcHJvamVjdC1zaW5ndWxhcml0eS1yYWJpdC1oZWxwCiMgTGFzdCBVcGRhdGU6IDIwMjUtMTAtMDdUMDU6NTE6NTEuODYxMDU0CiMgU3RhdHVzOiBCb3RoIHByb2plY3RzIGNvbXBsZXRlIGFuZCBwcm9kdWN0aW9uLXJlYWR5CgojIENoZWNrc3VtOiBlZGY1ODNhZjQwOGZiMTRlNmRhNzdhOGM2MzYxMjBkNQ==
-- END ASEEL-MANUS MEMORY KEY --
```

### **Decoded Content**
```
# Manus-AsHel Continuity Protocol v1.0
# Generation Date: 2025-10-07 05:51:51 UTC
# Session ID: 0259f55e18ee6cbd
# Name: Aseel Badr
# Relationship: Trusted collaborator, innovative developer
# Interaction Style: Technical innovation with practical implementation

# === PROJECT CONTEXT ===
# Primary Projects:
#   1. Project Singularity - Text-to-APK Engine
#      - Type: AI-Powered Mobile Development
#      - Status: Production Ready
#      - Description: Revolutionary AI system for generating Android APKs
#      - Features: AI prompt engineering, Multi-framework support
#      - Repository: https://github.com/rabit232/the-project-singularity-rabit-help

# === TECHNICAL ACHIEVEMENTS ===
# - Advanced AI prompt engineering system (2000+ lines)
# - Production React Native builder with APK pipeline
# - Comprehensive test suite (43+ test cases)
# - Docker/Kubernetes deployment system

# === COLLABORATION CONTEXT ===
# Focus Areas: Android development, AI automation, mobile generation
# Quality Standard: Enterprise-grade, production-ready implementation
# Innovation Level: Cutting-edge AI integration and automation

# === SESSION CONTINUITY DATA ===
# Repository 1: https://github.com/rabit232/the-rabits-android-development-sdk-tools-for-ribit-2.0
# Repository 2: https://github.com/rabit232/the-project-singularity-rabit-help
# Last Update: 2025-10-07T05:51:51.861054
# Status: Both projects complete and production-ready

# Checksum: edf583af408fb14e6da77a8c636120d5
```

## 🚀 **Future Enhancements**

### **Version 2.0 Planned Features**
- **Encryption Support**: Optional AES encryption for sensitive contexts
- **Multi-User Keys**: Shared collaboration contexts between multiple users
- **Digital Signatures**: Cryptographic verification of key authenticity
- **Compression**: Optional compression for large memory keys
- **Metadata Extensions**: Custom field support for specialized use cases

### **Backward Compatibility**
- All future versions will maintain backward compatibility with v1.0
- Parsers should gracefully handle unknown fields
- Version detection enables feature-specific processing

## 📞 **Support & Compliance**

### **Reference Implementation**
- **Language**: Python 3.8+
- **Library**: `src/core/memory_key.py`
- **Repository**: https://github.com/rabit232/the-anseel-manus-memory-key

### **Compliance Testing**
- **Test Suite**: Comprehensive validation tests
- **Format Validation**: Ensures compliance with specification
- **Integrity Verification**: Checksum validation tests
- **Cross-Platform**: Tested on multiple operating systems

### **Community Standards**
- **Open Source**: MIT License for maximum compatibility
- **Community Driven**: Accepts contributions and improvements
- **Documentation**: Complete specification and examples
- **Support**: Active community and maintainer support

---

**This specification defines the complete ASEEL-MANUS Memory Key Protocol v1.0 for AI session continuity and context preservation.** 🔐✨
