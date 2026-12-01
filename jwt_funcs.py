"""مولّد تلقائياً — مكتبة jwt لـ APL.

رموز JWT.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jwt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JWT_FUNCS = {
    "جي_دبليو_تي_أنواع_خيارات": "jwt.types.Options",
    "جي_دبليو_تي_أنواع_سيج_خيارات": "jwt.types.SigOptions",
    "جي_دبليو_تي_أنواع_فول_خيارات": "jwt.types.FullOptions",
    "جي_دبليو_تي_ابي_جوت_بي_JWT": "jwt.api_jwt.PyJWT",
    "جي_دبليو_تي_ابي_جوت_بي_JWT_ديكود": "jwt.api_jwt.PyJWT.decode",
    "جي_دبليو_تي_ابي_جوت_بي_JWT_ديكود_كومبليت": "jwt.api_jwt.PyJWT.decode_complete",
    "جي_دبليو_تي_ابي_جوت_بي_JWT_ينكود": "jwt.api_jwt.PyJWT.encode",
    "جي_دبليو_تي_ابي_جوس_بي_JWS": "jwt.api_jws.PyJWS",
    "جي_دبليو_تي_ابي_جوس_بي_JWS_جلب_الجوريثم_حسب_اسم": "jwt.api_jws.PyJWS.get_algorithm_by_name",
    "جي_دبليو_تي_ابي_جوس_بي_JWS_جلب_الجوريثمس": "jwt.api_jws.PyJWS.get_algorithms",
    "جي_دبليو_تي_ابي_جوس_بي_JWS_جلب_ونفيريفيد_هيدير": "jwt.api_jws.PyJWS.get_unverified_header",
    "جي_دبليو_تي_ابي_جوس_بي_JWS_ديكود": "jwt.api_jws.PyJWS.decode",
    "جي_دبليو_تي_ابي_جوس_بي_JWS_ديكود_كومبليت": "jwt.api_jws.PyJWS.decode_complete",
    "جي_دبليو_تي_ابي_جوس_بي_JWS_ريجيستير_الجوريثم": "jwt.api_jws.PyJWS.register_algorithm",
    "جي_دبليو_تي_ابي_جوس_بي_JWS_ونريجيستير_الجوريثم": "jwt.api_jws.PyJWS.unregister_algorithm",
    "جي_دبليو_تي_ابي_جوس_بي_JWS_ينكود": "jwt.api_jws.PyJWS.encode",
    "جي_دبليو_تي_ابي_جوك_بي_JWK": "jwt.api_jwk.PyJWK",
    "جي_دبليو_تي_ابي_جوك_بي_JWK_ضبط": "jwt.api_jwk.PyJWKSet",
    "جي_دبليو_تي_ابي_جوك_بي_JWK_ضبط_فروم_جسون": "jwt.api_jwk.PyJWKSet.from_json",
    "جي_دبليو_تي_ابي_جوك_بي_JWK_ضبط_فروم_قاموس": "jwt.api_jwk.PyJWKSet.from_dict",
    "جي_دبليو_تي_ابي_جوك_بي_JWK_فروم_جسون": "jwt.api_jwk.PyJWK.from_json",
    "جي_دبليو_تي_ابي_جوك_بي_JWK_فروم_قاموس": "jwt.api_jwk.PyJWK.from_dict",
    "جي_دبليو_تي_ابي_جوك_بي_JWT_ضبط_ويث_تيميستامب": "jwt.api_jwk.PyJWTSetWithTimestamp",
    "جي_دبليو_تي_ابي_جوك_بي_JWT_ضبط_ويث_تيميستامب_جلب_تيميستامب": "jwt.api_jwk.PyJWTSetWithTimestamp.get_timestamp",
    "جي_دبليو_تي_ابي_جوك_بي_JWT_ضبط_ويث_تيميستامب_جلب_جوك_ضبط": "jwt.api_jwk.PyJWTSetWithTimestamp.get_jwk_set",
    "جي_دبليو_تي_الجوريثمس_EC_الجوريثم": "jwt.algorithms.ECAlgorithm",
    "جي_دبليو_تي_الجوريثمس_EC_الجوريثم_إلى_جوك": "jwt.algorithms.ECAlgorithm.to_jwk",
    "جي_دبليو_تي_الجوريثمس_EC_الجوريثم_بريبار_مفتاح": "jwt.algorithms.ECAlgorithm.prepare_key",
    "جي_دبليو_تي_الجوريثمس_EC_الجوريثم_سيجن": "jwt.algorithms.ECAlgorithm.sign",
    "جي_دبليو_تي_الجوريثمس_EC_الجوريثم_فروم_جوك": "jwt.algorithms.ECAlgorithm.from_jwk",
    "جي_دبليو_تي_الجوريثمس_EC_الجوريثم_فيريفي": "jwt.algorithms.ECAlgorithm.verify",
    "جي_دبليو_تي_الجوريثمس_HMAC_الجوريثم": "jwt.algorithms.HMACAlgorithm",
    "جي_دبليو_تي_الجوريثمس_HMAC_الجوريثم_إلى_جوك": "jwt.algorithms.HMACAlgorithm.to_jwk",
    "جي_دبليو_تي_الجوريثمس_HMAC_الجوريثم_بريبار_مفتاح": "jwt.algorithms.HMACAlgorithm.prepare_key",
    "جي_دبليو_تي_الجوريثمس_HMAC_الجوريثم_تشيك_مفتاح_طول": "jwt.algorithms.HMACAlgorithm.check_key_length",
    "جي_دبليو_تي_الجوريثمس_HMAC_الجوريثم_سيجن": "jwt.algorithms.HMACAlgorithm.sign",
    "جي_دبليو_تي_الجوريثمس_HMAC_الجوريثم_شا256": "jwt.algorithms.HMACAlgorithm.SHA256",
    "جي_دبليو_تي_الجوريثمس_HMAC_الجوريثم_شا384": "jwt.algorithms.HMACAlgorithm.SHA384",
    "جي_دبليو_تي_الجوريثمس_HMAC_الجوريثم_شا512": "jwt.algorithms.HMACAlgorithm.SHA512",
    "جي_دبليو_تي_الجوريثمس_HMAC_الجوريثم_فروم_جوك": "jwt.algorithms.HMACAlgorithm.from_jwk",
    "جي_دبليو_تي_الجوريثمس_HMAC_الجوريثم_فيريفي": "jwt.algorithms.HMACAlgorithm.verify",
    "جي_دبليو_تي_الجوريثمس_OKP_الجوريثم": "jwt.algorithms.OKPAlgorithm",
    "جي_دبليو_تي_الجوريثمس_OKP_الجوريثم_إلى_جوك": "jwt.algorithms.OKPAlgorithm.to_jwk",
    "جي_دبليو_تي_الجوريثمس_OKP_الجوريثم_بريبار_مفتاح": "jwt.algorithms.OKPAlgorithm.prepare_key",
    "جي_دبليو_تي_الجوريثمس_OKP_الجوريثم_سيجن": "jwt.algorithms.OKPAlgorithm.sign",
    "جي_دبليو_تي_الجوريثمس_OKP_الجوريثم_فروم_جوك": "jwt.algorithms.OKPAlgorithm.from_jwk",
    "جي_دبليو_تي_الجوريثمس_OKP_الجوريثم_فيريفي": "jwt.algorithms.OKPAlgorithm.verify",
    "جي_دبليو_تي_الجوريثمس_RSA_الجوريثم": "jwt.algorithms.RSAAlgorithm",
    "جي_دبليو_تي_الجوريثمس_RSA_الجوريثم_إلى_جوك": "jwt.algorithms.RSAAlgorithm.to_jwk",
    "جي_دبليو_تي_الجوريثمس_RSA_الجوريثم_بريبار_مفتاح": "jwt.algorithms.RSAAlgorithm.prepare_key",
    "جي_دبليو_تي_الجوريثمس_RSA_الجوريثم_تشيك_مفتاح_طول": "jwt.algorithms.RSAAlgorithm.check_key_length",
    "جي_دبليو_تي_الجوريثمس_RSA_الجوريثم_سيجن": "jwt.algorithms.RSAAlgorithm.sign",
    "جي_دبليو_تي_الجوريثمس_RSA_الجوريثم_فروم_جوك": "jwt.algorithms.RSAAlgorithm.from_jwk",
    "جي_دبليو_تي_الجوريثمس_RSA_الجوريثم_فيريفي": "jwt.algorithms.RSAAlgorithm.verify",
    "جي_دبليو_تي_الجوريثمس_الجوريثم": "jwt.algorithms.Algorithm",
    "جي_دبليو_تي_الجوريثمس_الجوريثم_إلى_جوك": "jwt.algorithms.Algorithm.to_jwk",
    "جي_دبليو_تي_الجوريثمس_الجوريثم_بريبار_مفتاح": "jwt.algorithms.Algorithm.prepare_key",
    "جي_دبليو_تي_الجوريثمس_الجوريثم_تشيك_كريبتو_مفتاح_نوع": "jwt.algorithms.Algorithm.check_crypto_key_type",
    "جي_دبليو_تي_الجوريثمس_الجوريثم_تشيك_مفتاح_طول": "jwt.algorithms.Algorithm.check_key_length",
    "جي_دبليو_تي_الجوريثمس_الجوريثم_سيجن": "jwt.algorithms.Algorithm.sign",
    "جي_دبليو_تي_الجوريثمس_الجوريثم_فروم_جوك": "jwt.algorithms.Algorithm.from_jwk",
    "جي_دبليو_تي_الجوريثمس_الجوريثم_فيريفي": "jwt.algorithms.Algorithm.verify",
    "جي_دبليو_تي_الجوريثمس_الجوريثم_كومبوت_هاش_ديجيست": "jwt.algorithms.Algorithm.compute_hash_digest",
    "جي_دبليو_تي_الجوريثمس_جلب_افتراضي_الجوريثمس": "jwt.algorithms.get_default_algorithms",
    "جي_دبليو_تي_الجوريثمس_رسابس_الجوريثم": "jwt.algorithms.RSAPSSAlgorithm",
    "جي_دبليو_تي_الجوريثمس_رسابس_الجوريثم_سيجن": "jwt.algorithms.RSAPSSAlgorithm.sign",
    "جي_دبليو_تي_الجوريثمس_رسابس_الجوريثم_فيريفي": "jwt.algorithms.RSAPSSAlgorithm.verify",
    "جي_دبليو_تي_الجوريثمس_لاشيء_الجوريثم": "jwt.algorithms.NoneAlgorithm",
    "جي_دبليو_تي_الجوريثمس_لاشيء_الجوريثم_إلى_جوك": "jwt.algorithms.NoneAlgorithm.to_jwk",
    "جي_دبليو_تي_الجوريثمس_لاشيء_الجوريثم_بريبار_مفتاح": "jwt.algorithms.NoneAlgorithm.prepare_key",
    "جي_دبليو_تي_الجوريثمس_لاشيء_الجوريثم_سيجن": "jwt.algorithms.NoneAlgorithm.sign",
    "جي_دبليو_تي_الجوريثمس_لاشيء_الجوريثم_فروم_جوك": "jwt.algorithms.NoneAlgorithm.from_jwk",
    "جي_دبليو_تي_الجوريثمس_لاشيء_الجوريثم_فيريفي": "jwt.algorithms.NoneAlgorithm.verify",
    "جي_دبليو_تي_جوك_ضبط_ذاكرة_مؤقتة_JWK_ضبط_ذاكرة_مؤقتة": "jwt.jwk_set_cache.JWKSetCache",
    "جي_دبليو_تي_جوك_ضبط_ذاكرة_مؤقتة_JWK_ضبط_ذاكرة_مؤقتة_بوت": "jwt.jwk_set_cache.JWKSetCache.put",
    "جي_دبليو_تي_جوك_ضبط_ذاكرة_مؤقتة_JWK_ضبط_ذاكرة_مؤقتة_جلب": "jwt.jwk_set_cache.JWKSetCache.get",
    "جي_دبليو_تي_جوك_ضبط_ذاكرة_مؤقتة_JWK_ضبط_ذاكرة_مؤقتة_هل_منتهي": "jwt.jwk_set_cache.JWKSetCache.is_expired",
    "جي_دبليو_تي_جوكس_كلينت_بي_JWK_كلينت": "jwt.jwks_client.PyJWKClient",
    "جي_دبليو_تي_جوكس_كلينت_بي_JWK_كلينت_جلب_جوك_ضبط": "jwt.jwks_client.PyJWKClient.get_jwk_set",
    "جي_دبليو_تي_جوكس_كلينت_بي_JWK_كلينت_جلب_سيجنينج_مفاتيح": "jwt.jwks_client.PyJWKClient.get_signing_keys",
    "جي_دبليو_تي_جوكس_كلينت_بي_JWK_كلينت_جلب_سيجنينج_مفتاح": "jwt.jwks_client.PyJWKClient.get_signing_key",
    "جي_دبليو_تي_جوكس_كلينت_بي_JWK_كلينت_جلب_سيجنينج_مفتاح_فروم_جوت": "jwt.jwks_client.PyJWKClient.get_signing_key_from_jwt",
    "جي_دبليو_تي_جوكس_كلينت_بي_JWK_كلينت_طابق_كيد": "jwt.jwks_client.PyJWKClient.match_kid",
    "جي_دبليو_تي_جوكس_كلينت_بي_JWK_كلينت_فيتش_بيانات": "jwt.jwks_client.PyJWKClient.fetch_data",
    "جي_دبليو_تي_هيلب_معلومات": "jwt.help.info",
    "جي_دبليو_تي_هيلب_مين": "jwt.help.main",
    "جي_دبليو_تي_وارنينجس_ريموفيد_ين_بيجوت_3_وارنينج": "jwt.warnings.RemovedInPyjwt3Warning",
    "جي_دبليو_تي_وارنينجس_ينسيكور_مفتاح_طول_وارنينج": "jwt.warnings.InsecureKeyLengthWarning",
    "جي_دبليو_تي_وتيلس_أساس_64_ورل_ديكود": "jwt.utils.base64url_decode",
    "جي_دبليو_تي_وتيلس_أساس_64_ورل_ينكود": "jwt.utils.base64url_encode",
    "جي_دبليو_تي_وتيلس_إلى_أساس_64_ورل_وينت": "jwt.utils.to_base64url_uint",
    "جي_دبليو_تي_وتيلس_بايتات_إلى_رقم": "jwt.utils.bytes_to_number",
    "جي_دبليو_تي_وتيلس_بايتات_فروم_صحيح": "jwt.utils.bytes_from_int",
    "جي_دبليو_تي_وتيلس_دير_إلى_راو_سيجناتور": "jwt.utils.der_to_raw_signature",
    "جي_دبليو_تي_وتيلس_راو_إلى_دير_سيجناتور": "jwt.utils.raw_to_der_signature",
    "جي_دبليو_تي_وتيلس_رقم_إلى_بايتات": "jwt.utils.number_to_bytes",
    "جي_دبليو_تي_وتيلس_فروم_أساس_64_ورل_وينت": "jwt.utils.from_base64url_uint",
    "جي_دبليو_تي_وتيلس_فورك_بايتات": "jwt.utils.force_bytes",
    "جي_دبليو_تي_وتيلس_هل_بيم_فورمات": "jwt.utils.is_pem_format",
    "جي_دبليو_تي_وتيلس_هل_سش_مفتاح": "jwt.utils.is_ssh_key",
    "جي_دبليو_تي_يكسيبتيونس_بي_JWK_خطأ": "jwt.exceptions.PyJWKError",
    "جي_دبليو_تي_يكسيبتيونس_بي_JWK_ضبط_خطأ": "jwt.exceptions.PyJWKSetError",
    "جي_دبليو_تي_يكسيبتيونس_بي_JWK_كلينت_خطأ": "jwt.exceptions.PyJWKClientError",
    "جي_دبليو_تي_يكسيبتيونس_بي_JWK_كلينت_كونيكتيون_خطأ": "jwt.exceptions.PyJWKClientConnectionError",
    "جي_دبليو_تي_يكسيبتيونس_بي_JWT_خطأ": "jwt.exceptions.PyJWTError",
    "جي_دبليو_تي_يكسيبتيونس_ديكود_خطأ": "jwt.exceptions.DecodeError",
    "جي_دبليو_تي_يكسيبتيونس_منتهي_سيجناتور_خطأ": "jwt.exceptions.ExpiredSignatureError",
    "جي_دبليو_تي_يكسيبتيونس_ميسينج_ريكويريد_كليم_خطأ": "jwt.exceptions.MissingRequiredClaimError",
    "جي_دبليو_تي_يكسيبتيونس_ميسينج_كريبتوجرافي_خطأ": "jwt.exceptions.MissingCryptographyError",
    "جي_دبليو_تي_يكسيبتيونس_يماتور_سيجناتور_خطأ": "jwt.exceptions.ImmatureSignatureError",
    "جي_دبليو_تي_يكسيبتيونس_ينفاليد_JTI_خطأ": "jwt.exceptions.InvalidJTIError",
    "جي_دبليو_تي_يكسيبتيونس_ينفاليد_الجوريثم_خطأ": "jwt.exceptions.InvalidAlgorithmError",
    "جي_دبليو_تي_يكسيبتيونس_ينفاليد_اودينك_خطأ": "jwt.exceptions.InvalidAudienceError",
    "جي_دبليو_تي_يكسيبتيونس_ينفاليد_توكين_خطأ": "jwt.exceptions.InvalidTokenError",
    "جي_دبليو_تي_يكسيبتيونس_ينفاليد_سوبجيكت_خطأ": "jwt.exceptions.InvalidSubjectError",
    "جي_دبليو_تي_يكسيبتيونس_ينفاليد_سيجناتور_خطأ": "jwt.exceptions.InvalidSignatureError",
    "جي_دبليو_تي_يكسيبتيونس_ينفاليد_مفتاح_خطأ": "jwt.exceptions.InvalidKeyError",
    "جي_دبليو_تي_يكسيبتيونس_ينفاليد_يسويد_عند_خطأ": "jwt.exceptions.InvalidIssuedAtError",
    "جي_دبليو_تي_يكسيبتيونس_ينفاليد_يسوير_خطأ": "jwt.exceptions.InvalidIssuerError",
}

JWT_CONSTS = {
    "جي_دبليو_تي_ابي_جوت_TYPE_تشيكينج": "jwt.api_jwt.TYPE_CHECKING",
    "جي_دبليو_تي_ابي_جوس_TYPE_تشيكينج": "jwt.api_jws.TYPE_CHECKING",
    "جي_دبليو_تي_الجوريثمس_TYPE_تشيكينج": "jwt.algorithms.TYPE_CHECKING",
}

IMPORT_MODULES = ['jwt', 'jwt.algorithms', 'jwt.api_jwk', 'jwt.api_jws', 'jwt.api_jwt', 'jwt.exceptions', 'jwt.help', 'jwt.jwk_set_cache', 'jwt.jwks_client', 'jwt.types', 'jwt.utils', 'jwt.warnings']
IMPORT_CHECK = r"(?<![\w.])(?:jwt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JWT_HELP = [
    "# jwt - رموز JWT",
]

_JWT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jwt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JWT_CONSTS:
        return JWT_CONSTS[word]
    if word in JWT_FUNCS:
        return JWT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JWT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JWT_TOKEN.sub(_jwt_replace, text)
