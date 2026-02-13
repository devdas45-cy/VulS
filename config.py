TIMEOUT = 5
MAX_DEPTH = 2
MAX_THREADS = 5

USER_AGENT = "VulS-Scanner/1.0"

COMMON_PORTS = [21, 22, 25, 80, 110, 143, 443, 3306, 8080]

SQLI_PAYLOADS = [
    "' OR '1'='1",
    '" OR "1"="1'
]

XSS_PAYLOADS = [
    "<script>VULS_XSS_TEST</script>",
    "\"'><script>VULS_XSS_TEST</script>"
]
