class LibVulns():
    insecure_lib_imports = [
        {'lib_name': 'pickle', 'severity_level': 'Moderate', 'security_concern': 'Insecure deserialization library \'pickle\' imported'},
        {'lib_name': 'marshal', 'severity_level': 'Moderate', 'security_concern': 'Insecure deserialization library \'marshal\' imported, intended for internal python use. No security measures'},
        {'lib_name': 'yaml', 'severity_level': 'Low', 'security_concern': 'Pyyaml can instantiate objects not of type \'SafeLoader\' using \'yaml.load()\'. This allows for remote code execution(RCE).'},
        {'lib_name': 'telnetlib', 'severity_level': 'High', 'security_concern': 'Use of insecure/deprecated \'telnetlib\'. Use \'paramiko\' (SSH) instead.'},
        {'lib_name': 'hashlib', 'severity_level': 'Low', 'security_concern': 'Use of libraries md5 or sha1 hashes is not secure and should be avoided for security sensitive tasks.'},
        {'lib_name': 'random', 'severity_level': 'Moderate', 'security_concern': 'Imported library \'random\' uses Pseudo-Random number generators(PRNG) and are predictable. Use \'secrets\' for passwords, tokens, or security key generation.'},
    ]
