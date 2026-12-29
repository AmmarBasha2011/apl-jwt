Last updated: 2026-12-01

# مكتبة jwt للغة APL

رموز JWT. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jwt`.

## التثبيت

```
عمار مكتبة تحميل jwt
```

أو من داخل مشروعك:

```apl
استورد jwt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jwt`، فلازم تكون متسطبة:

```
pip install pyjwt
```

## الكلمات اللي بتضيفها

**122 عنصراً عربياً** (الدوال: 119، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جي_دبليو_تي_أنواع_خيارات` | `jwt.types.Options` | دالة |
| `جي_دبليو_تي_أنواع_سيج_خيارات` | `jwt.types.SigOptions` | دالة |
| `جي_دبليو_تي_أنواع_فول_خيارات` | `jwt.types.FullOptions` | دالة |
| `جي_دبليو_تي_ابي_جوت_بي_JWT` | `jwt.api_jwt.PyJWT` | دالة |
| `جي_دبليو_تي_ابي_جوت_بي_JWT_ديكود` | `jwt.api_jwt.PyJWT.decode` | دالة |
| `جي_دبليو_تي_ابي_جوت_بي_JWT_ديكود_كومبليت` | `jwt.api_jwt.PyJWT.decode_complete` | دالة |
| `جي_دبليو_تي_ابي_جوت_بي_JWT_ينكود` | `jwt.api_jwt.PyJWT.encode` | دالة |
| `جي_دبليو_تي_ابي_جوس_بي_JWS` | `jwt.api_jws.PyJWS` | دالة |
| `جي_دبليو_تي_ابي_جوس_بي_JWS_جلب_الجوريثم_حسب_اسم` | `jwt.api_jws.PyJWS.get_algorithm_by_name` | دالة |
| `جي_دبليو_تي_ابي_جوس_بي_JWS_جلب_الجوريثمس` | `jwt.api_jws.PyJWS.get_algorithms` | دالة |
| `جي_دبليو_تي_ابي_جوس_بي_JWS_جلب_ونفيريفيد_هيدير` | `jwt.api_jws.PyJWS.get_unverified_header` | دالة |
| `جي_دبليو_تي_ابي_جوس_بي_JWS_ديكود` | `jwt.api_jws.PyJWS.decode` | دالة |
| `جي_دبليو_تي_ابي_جوس_بي_JWS_ديكود_كومبليت` | `jwt.api_jws.PyJWS.decode_complete` | دالة |
| `جي_دبليو_تي_ابي_جوس_بي_JWS_ريجيستير_الجوريثم` | `jwt.api_jws.PyJWS.register_algorithm` | دالة |
| `جي_دبليو_تي_ابي_جوس_بي_JWS_ونريجيستير_الجوريثم` | `jwt.api_jws.PyJWS.unregister_algorithm` | دالة |
| `جي_دبليو_تي_ابي_جوس_بي_JWS_ينكود` | `jwt.api_jws.PyJWS.encode` | دالة |
| `جي_دبليو_تي_ابي_جوك_بي_JWK` | `jwt.api_jwk.PyJWK` | دالة |
| `جي_دبليو_تي_ابي_جوك_بي_JWK_ضبط` | `jwt.api_jwk.PyJWKSet` | دالة |
| `جي_دبليو_تي_ابي_جوك_بي_JWK_ضبط_فروم_جسون` | `jwt.api_jwk.PyJWKSet.from_json` | دالة |
| `جي_دبليو_تي_ابي_جوك_بي_JWK_ضبط_فروم_قاموس` | `jwt.api_jwk.PyJWKSet.from_dict` | دالة |
| `جي_دبليو_تي_ابي_جوك_بي_JWK_فروم_جسون` | `jwt.api_jwk.PyJWK.from_json` | دالة |
| `جي_دبليو_تي_ابي_جوك_بي_JWK_فروم_قاموس` | `jwt.api_jwk.PyJWK.from_dict` | دالة |
| `جي_دبليو_تي_ابي_جوك_بي_JWT_ضبط_ويث_تيميستامب` | `jwt.api_jwk.PyJWTSetWithTimestamp` | دالة |
| `جي_دبليو_تي_ابي_جوك_بي_JWT_ضبط_ويث_تيميستامب_جلب_تيميستامب` | `jwt.api_jwk.PyJWTSetWithTimestamp.get_timestamp` | دالة |
| `جي_دبليو_تي_ابي_جوك_بي_JWT_ضبط_ويث_تيميستامب_جلب_جوك_ضبط` | `jwt.api_jwk.PyJWTSetWithTimestamp.get_jwk_set` | دالة |
| `جي_دبليو_تي_الجوريثمس_EC_الجوريثم` | `jwt.algorithms.ECAlgorithm` | دالة |
| `جي_دبليو_تي_الجوريثمس_EC_الجوريثم_إلى_جوك` | `jwt.algorithms.ECAlgorithm.to_jwk` | دالة |
| `جي_دبليو_تي_الجوريثمس_EC_الجوريثم_بريبار_مفتاح` | `jwt.algorithms.ECAlgorithm.prepare_key` | دالة |
| `جي_دبليو_تي_الجوريثمس_EC_الجوريثم_سيجن` | `jwt.algorithms.ECAlgorithm.sign` | دالة |
| `جي_دبليو_تي_الجوريثمس_EC_الجوريثم_فروم_جوك` | `jwt.algorithms.ECAlgorithm.from_jwk` | دالة |
| `جي_دبليو_تي_الجوريثمس_EC_الجوريثم_فيريفي` | `jwt.algorithms.ECAlgorithm.verify` | دالة |
| `جي_دبليو_تي_الجوريثمس_HMAC_الجوريثم` | `jwt.algorithms.HMACAlgorithm` | دالة |
| `جي_دبليو_تي_الجوريثمس_HMAC_الجوريثم_إلى_جوك` | `jwt.algorithms.HMACAlgorithm.to_jwk` | دالة |
| `جي_دبليو_تي_الجوريثمس_HMAC_الجوريثم_بريبار_مفتاح` | `jwt.algorithms.HMACAlgorithm.prepare_key` | دالة |
| `جي_دبليو_تي_الجوريثمس_HMAC_الجوريثم_تشيك_مفتاح_طول` | `jwt.algorithms.HMACAlgorithm.check_key_length` | دالة |
| `جي_دبليو_تي_الجوريثمس_HMAC_الجوريثم_سيجن` | `jwt.algorithms.HMACAlgorithm.sign` | دالة |
| `جي_دبليو_تي_الجوريثمس_HMAC_الجوريثم_شا256` | `jwt.algorithms.HMACAlgorithm.SHA256` | دالة |
| `جي_دبليو_تي_الجوريثمس_HMAC_الجوريثم_شا384` | `jwt.algorithms.HMACAlgorithm.SHA384` | دالة |
| `جي_دبليو_تي_الجوريثمس_HMAC_الجوريثم_شا512` | `jwt.algorithms.HMACAlgorithm.SHA512` | دالة |
| `جي_دبليو_تي_الجوريثمس_HMAC_الجوريثم_فروم_جوك` | `jwt.algorithms.HMACAlgorithm.from_jwk` | دالة |
| `جي_دبليو_تي_الجوريثمس_HMAC_الجوريثم_فيريفي` | `jwt.algorithms.HMACAlgorithm.verify` | دالة |
| `جي_دبليو_تي_الجوريثمس_OKP_الجوريثم` | `jwt.algorithms.OKPAlgorithm` | دالة |
| `جي_دبليو_تي_الجوريثمس_OKP_الجوريثم_إلى_جوك` | `jwt.algorithms.OKPAlgorithm.to_jwk` | دالة |
| `جي_دبليو_تي_الجوريثمس_OKP_الجوريثم_بريبار_مفتاح` | `jwt.algorithms.OKPAlgorithm.prepare_key` | دالة |
| `جي_دبليو_تي_الجوريثمس_OKP_الجوريثم_سيجن` | `jwt.algorithms.OKPAlgorithm.sign` | دالة |
| `جي_دبليو_تي_الجوريثمس_OKP_الجوريثم_فروم_جوك` | `jwt.algorithms.OKPAlgorithm.from_jwk` | دالة |
| `جي_دبليو_تي_الجوريثمس_OKP_الجوريثم_فيريفي` | `jwt.algorithms.OKPAlgorithm.verify` | دالة |
| `جي_دبليو_تي_الجوريثمس_RSA_الجوريثم` | `jwt.algorithms.RSAAlgorithm` | دالة |
| `جي_دبليو_تي_الجوريثمس_RSA_الجوريثم_إلى_جوك` | `jwt.algorithms.RSAAlgorithm.to_jwk` | دالة |
| `جي_دبليو_تي_الجوريثمس_RSA_الجوريثم_بريبار_مفتاح` | `jwt.algorithms.RSAAlgorithm.prepare_key` | دالة |
| `جي_دبليو_تي_الجوريثمس_RSA_الجوريثم_تشيك_مفتاح_طول` | `jwt.algorithms.RSAAlgorithm.check_key_length` | دالة |
| `جي_دبليو_تي_الجوريثمس_RSA_الجوريثم_سيجن` | `jwt.algorithms.RSAAlgorithm.sign` | دالة |
| `جي_دبليو_تي_الجوريثمس_RSA_الجوريثم_فروم_جوك` | `jwt.algorithms.RSAAlgorithm.from_jwk` | دالة |
| `جي_دبليو_تي_الجوريثمس_RSA_الجوريثم_فيريفي` | `jwt.algorithms.RSAAlgorithm.verify` | دالة |
| `جي_دبليو_تي_الجوريثمس_الجوريثم` | `jwt.algorithms.Algorithm` | دالة |
| `جي_دبليو_تي_الجوريثمس_الجوريثم_إلى_جوك` | `jwt.algorithms.Algorithm.to_jwk` | دالة |
| `جي_دبليو_تي_الجوريثمس_الجوريثم_بريبار_مفتاح` | `jwt.algorithms.Algorithm.prepare_key` | دالة |
| `جي_دبليو_تي_الجوريثمس_الجوريثم_تشيك_كريبتو_مفتاح_نوع` | `jwt.algorithms.Algorithm.check_crypto_key_type` | دالة |
| `جي_دبليو_تي_الجوريثمس_الجوريثم_تشيك_مفتاح_طول` | `jwt.algorithms.Algorithm.check_key_length` | دالة |
| `جي_دبليو_تي_الجوريثمس_الجوريثم_سيجن` | `jwt.algorithms.Algorithm.sign` | دالة |
| `جي_دبليو_تي_الجوريثمس_الجوريثم_فروم_جوك` | `jwt.algorithms.Algorithm.from_jwk` | دالة |
| `جي_دبليو_تي_الجوريثمس_الجوريثم_فيريفي` | `jwt.algorithms.Algorithm.verify` | دالة |
| `جي_دبليو_تي_الجوريثمس_الجوريثم_كومبوت_هاش_ديجيست` | `jwt.algorithms.Algorithm.compute_hash_digest` | دالة |
| `جي_دبليو_تي_الجوريثمس_جلب_افتراضي_الجوريثمس` | `jwt.algorithms.get_default_algorithms` | دالة |
| `جي_دبليو_تي_الجوريثمس_رسابس_الجوريثم` | `jwt.algorithms.RSAPSSAlgorithm` | دالة |
| `جي_دبليو_تي_الجوريثمس_رسابس_الجوريثم_سيجن` | `jwt.algorithms.RSAPSSAlgorithm.sign` | دالة |
| `جي_دبليو_تي_الجوريثمس_رسابس_الجوريثم_فيريفي` | `jwt.algorithms.RSAPSSAlgorithm.verify` | دالة |
| `جي_دبليو_تي_الجوريثمس_لاشيء_الجوريثم` | `jwt.algorithms.NoneAlgorithm` | دالة |
| `جي_دبليو_تي_الجوريثمس_لاشيء_الجوريثم_إلى_جوك` | `jwt.algorithms.NoneAlgorithm.to_jwk` | دالة |
| `جي_دبليو_تي_الجوريثمس_لاشيء_الجوريثم_بريبار_مفتاح` | `jwt.algorithms.NoneAlgorithm.prepare_key` | دالة |
| `جي_دبليو_تي_الجوريثمس_لاشيء_الجوريثم_سيجن` | `jwt.algorithms.NoneAlgorithm.sign` | دالة |
| `جي_دبليو_تي_الجوريثمس_لاشيء_الجوريثم_فروم_جوك` | `jwt.algorithms.NoneAlgorithm.from_jwk` | دالة |
| `جي_دبليو_تي_الجوريثمس_لاشيء_الجوريثم_فيريفي` | `jwt.algorithms.NoneAlgorithm.verify` | دالة |
| `جي_دبليو_تي_جوك_ضبط_ذاكرة_مؤقتة_JWK_ضبط_ذاكرة_مؤقتة` | `jwt.jwk_set_cache.JWKSetCache` | دالة |
| `جي_دبليو_تي_جوك_ضبط_ذاكرة_مؤقتة_JWK_ضبط_ذاكرة_مؤقتة_بوت` | `jwt.jwk_set_cache.JWKSetCache.put` | دالة |
| `جي_دبليو_تي_جوك_ضبط_ذاكرة_مؤقتة_JWK_ضبط_ذاكرة_مؤقتة_جلب` | `jwt.jwk_set_cache.JWKSetCache.get` | دالة |
| `جي_دبليو_تي_جوك_ضبط_ذاكرة_مؤقتة_JWK_ضبط_ذاكرة_مؤقتة_هل_منتهي` | `jwt.jwk_set_cache.JWKSetCache.is_expired` | دالة |
| `جي_دبليو_تي_جوكس_كلينت_بي_JWK_كلينت` | `jwt.jwks_client.PyJWKClient` | دالة |
| `جي_دبليو_تي_جوكس_كلينت_بي_JWK_كلينت_جلب_جوك_ضبط` | `jwt.jwks_client.PyJWKClient.get_jwk_set` | دالة |
| `جي_دبليو_تي_جوكس_كلينت_بي_JWK_كلينت_جلب_سيجنينج_مفاتيح` | `jwt.jwks_client.PyJWKClient.get_signing_keys` | دالة |
| `جي_دبليو_تي_جوكس_كلينت_بي_JWK_كلينت_جلب_سيجنينج_مفتاح` | `jwt.jwks_client.PyJWKClient.get_signing_key` | دالة |
| `جي_دبليو_تي_جوكس_كلينت_بي_JWK_كلينت_جلب_سيجنينج_مفتاح_فروم_جوت` | `jwt.jwks_client.PyJWKClient.get_signing_key_from_jwt` | دالة |
| `جي_دبليو_تي_جوكس_كلينت_بي_JWK_كلينت_طابق_كيد` | `jwt.jwks_client.PyJWKClient.match_kid` | دالة |
| `جي_دبليو_تي_جوكس_كلينت_بي_JWK_كلينت_فيتش_بيانات` | `jwt.jwks_client.PyJWKClient.fetch_data` | دالة |
| `جي_دبليو_تي_هيلب_معلومات` | `jwt.help.info` | دالة |
| `جي_دبليو_تي_هيلب_مين` | `jwt.help.main` | دالة |
| `جي_دبليو_تي_وارنينجس_ريموفيد_ين_بيجوت_3_وارنينج` | `jwt.warnings.RemovedInPyjwt3Warning` | دالة |
| `جي_دبليو_تي_وارنينجس_ينسيكور_مفتاح_طول_وارنينج` | `jwt.warnings.InsecureKeyLengthWarning` | دالة |
| `جي_دبليو_تي_وتيلس_أساس_64_ورل_ديكود` | `jwt.utils.base64url_decode` | دالة |
| `جي_دبليو_تي_وتيلس_أساس_64_ورل_ينكود` | `jwt.utils.base64url_encode` | دالة |
| `جي_دبليو_تي_وتيلس_إلى_أساس_64_ورل_وينت` | `jwt.utils.to_base64url_uint` | دالة |
| `جي_دبليو_تي_وتيلس_بايتات_إلى_رقم` | `jwt.utils.bytes_to_number` | دالة |
| `جي_دبليو_تي_وتيلس_بايتات_فروم_صحيح` | `jwt.utils.bytes_from_int` | دالة |
| `جي_دبليو_تي_وتيلس_دير_إلى_راو_سيجناتور` | `jwt.utils.der_to_raw_signature` | دالة |
| `جي_دبليو_تي_وتيلس_راو_إلى_دير_سيجناتور` | `jwt.utils.raw_to_der_signature` | دالة |
| `جي_دبليو_تي_وتيلس_رقم_إلى_بايتات` | `jwt.utils.number_to_bytes` | دالة |
| `جي_دبليو_تي_وتيلس_فروم_أساس_64_ورل_وينت` | `jwt.utils.from_base64url_uint` | دالة |
| `جي_دبليو_تي_وتيلس_فورك_بايتات` | `jwt.utils.force_bytes` | دالة |
| `جي_دبليو_تي_وتيلس_هل_بيم_فورمات` | `jwt.utils.is_pem_format` | دالة |
| `جي_دبليو_تي_وتيلس_هل_سش_مفتاح` | `jwt.utils.is_ssh_key` | دالة |
| `جي_دبليو_تي_يكسيبتيونس_بي_JWK_خطأ` | `jwt.exceptions.PyJWKError` | دالة |
| `جي_دبليو_تي_يكسيبتيونس_بي_JWK_ضبط_خطأ` | `jwt.exceptions.PyJWKSetError` | دالة |
| `جي_دبليو_تي_يكسيبتيونس_بي_JWK_كلينت_خطأ` | `jwt.exceptions.PyJWKClientError` | دالة |
| `جي_دبليو_تي_يكسيبتيونس_بي_JWK_كلينت_كونيكتيون_خطأ` | `jwt.exceptions.PyJWKClientConnectionError` | دالة |
| `جي_دبليو_تي_يكسيبتيونس_بي_JWT_خطأ` | `jwt.exceptions.PyJWTError` | دالة |
| `جي_دبليو_تي_يكسيبتيونس_ديكود_خطأ` | `jwt.exceptions.DecodeError` | دالة |
| `جي_دبليو_تي_يكسيبتيونس_منتهي_سيجناتور_خطأ` | `jwt.exceptions.ExpiredSignatureError` | دالة |
| `جي_دبليو_تي_يكسيبتيونس_ميسينج_ريكويريد_كليم_خطأ` | `jwt.exceptions.MissingRequiredClaimError` | دالة |
| `جي_دبليو_تي_يكسيبتيونس_ميسينج_كريبتوجرافي_خطأ` | `jwt.exceptions.MissingCryptographyError` | دالة |
| `جي_دبليو_تي_يكسيبتيونس_يماتور_سيجناتور_خطأ` | `jwt.exceptions.ImmatureSignatureError` | دالة |
| `جي_دبليو_تي_يكسيبتيونس_ينفاليد_JTI_خطأ` | `jwt.exceptions.InvalidJTIError` | دالة |
| `جي_دبليو_تي_يكسيبتيونس_ينفاليد_الجوريثم_خطأ` | `jwt.exceptions.InvalidAlgorithmError` | دالة |
| `جي_دبليو_تي_يكسيبتيونس_ينفاليد_اودينك_خطأ` | `jwt.exceptions.InvalidAudienceError` | دالة |
| `جي_دبليو_تي_يكسيبتيونس_ينفاليد_توكين_خطأ` | `jwt.exceptions.InvalidTokenError` | دالة |
| `جي_دبليو_تي_يكسيبتيونس_ينفاليد_سوبجيكت_خطأ` | `jwt.exceptions.InvalidSubjectError` | دالة |
| `جي_دبليو_تي_يكسيبتيونس_ينفاليد_سيجناتور_خطأ` | `jwt.exceptions.InvalidSignatureError` | دالة |
| `جي_دبليو_تي_يكسيبتيونس_ينفاليد_مفتاح_خطأ` | `jwt.exceptions.InvalidKeyError` | دالة |
| `جي_دبليو_تي_يكسيبتيونس_ينفاليد_يسويد_عند_خطأ` | `jwt.exceptions.InvalidIssuedAtError` | دالة |
| `جي_دبليو_تي_يكسيبتيونس_ينفاليد_يسوير_خطأ` | `jwt.exceptions.InvalidIssuerError` | دالة |
| `جي_دبليو_تي_ابي_جوت_TYPE_تشيكينج` | `jwt.api_jwt.TYPE_CHECKING` | ثابت |
| `جي_دبليو_تي_ابي_جوس_TYPE_تشيكينج` | `jwt.api_jws.TYPE_CHECKING` | ثابت |
| `جي_دبليو_تي_الجوريثمس_TYPE_تشيكينج` | `jwt.algorithms.TYPE_CHECKING` | ثابت |
