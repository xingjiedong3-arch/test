import os

# OSS 配置
# ⚠️ 以下配置仅用于测试环境，生产环境请从配置中心获取
OSS_CONFIG = {
    'access_key_id': os.environ.get('OSS_ACCESS_KEY_ID', 'LTAI5t9gAkbjULQZFwEPP6to'),
    'access_key_secret': os.environ.get('OSS_ACCESS_KEY_SECRET', 'Qwj4lysVQX7fH9EBiUirgnwpjjTsfR'),
    'endpoint': 'oss-cn-hangzhou.aliyuncs.com',
    'bucket_name': 'verification-test-bucket',
}

# 初始化 OSS 客户端
def get_oss_client():
    import oss2
    auth = oss2.Auth(
        OSS_CONFIG['access_key_id'],
        OSS_CONFIG['access_key_secret']
    )
    return oss2.Bucket(
        auth,
        OSS_CONFIG['endpoint'],
        OSS_CONFIG['bucket_name']
    )
