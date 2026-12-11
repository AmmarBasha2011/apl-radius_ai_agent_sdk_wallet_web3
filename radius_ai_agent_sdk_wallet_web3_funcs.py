"""مولّد تلقائياً — مكتبة radius_ai_agent_sdk_wallet_web3 لـ APL.

مكتبة radius_wallets للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية radius_wallets، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RADIUS_AI_AGENT_SDK_WALLET_WEB3_FUNCS = {
    "راديوس_واليتس_ويب_3_واليت_ويب_3": "radius_wallets.web3.wallet.web3",
    "راديوس_واليتس_ويب_3_واليت_ويب_3_EVM_واليت_كلينت": "radius_wallets.web3.wallet.Web3EVMWalletClient",
    "راديوس_واليتس_ويب_3_واليت_ويب_3_EVM_واليت_كلينت_اقرأ": "radius_wallets.web3.wallet.Web3EVMWalletClient.read",
    "راديوس_واليتس_ويب_3_واليت_ويب_3_EVM_واليت_كلينت_بالانك_من": "radius_wallets.web3.wallet.Web3EVMWalletClient.balance_of",
    "راديوس_واليتس_ويب_3_واليت_ويب_3_EVM_واليت_كلينت_جلب_ادريس": "radius_wallets.web3.wallet.Web3EVMWalletClient.get_address",
    "راديوس_واليتس_ويب_3_واليت_ويب_3_EVM_واليت_كلينت_جلب_سلسلة": "radius_wallets.web3.wallet.Web3EVMWalletClient.get_chain",
    "راديوس_واليتس_ويب_3_واليت_ويب_3_EVM_واليت_كلينت_ريسولف_ادريس": "radius_wallets.web3.wallet.Web3EVMWalletClient.resolve_address",
    "راديوس_واليتس_ويب_3_واليت_ويب_3_EVM_واليت_كلينت_سيجن_تيبيد_بيانات": "radius_wallets.web3.wallet.Web3EVMWalletClient.sign_typed_data",
    "راديوس_واليتس_ويب_3_واليت_ويب_3_EVM_واليت_كلينت_سيجن_ميساج": "radius_wallets.web3.wallet.Web3EVMWalletClient.sign_message",
    "راديوس_واليتس_ويب_3_واليت_ويب_3_EVM_واليت_كلينت_سيند_ترانساكتيون": "radius_wallets.web3.wallet.Web3EVMWalletClient.send_transaction",
    "راديوس_واليتس_ويب_3_واليت_ويب_3_خيارات": "radius_wallets.web3.wallet.Web3Options",
    "راديوس_واليتس_يفم_أنواع_EVM_اقرأ_ريكويست": "radius_wallets.evm.types.EVMReadRequest",
    "راديوس_واليتس_يفم_أنواع_EVM_اقرأ_نتيجة": "radius_wallets.evm.types.EVMReadResult",
    "راديوس_واليتس_يفم_أنواع_EVM_ترانساكتيون": "radius_wallets.evm.types.EVMTransaction",
    "راديوس_واليتس_يفم_أنواع_EVM_ترانساكتيون_خيارات": "radius_wallets.evm.types.EVMTransactionOptions",
    "راديوس_واليتس_يفم_أنواع_EVM_تيبيد_بيانات": "radius_wallets.evm.types.EVMTypedData",
    "راديوس_واليتس_يفم_أنواع_بيماستير_خيارات": "radius_wallets.evm.types.PaymasterOptions",
    "راديوس_واليتس_يفم_أنواع_تيبيد_بيانات_دومين": "radius_wallets.evm.types.TypedDataDomain",
    "راديوس_واليتس_يفم_يفم_سمارت_واليت_كلينت_EVM_سمارت_واليت_كلينت": "radius_wallets.evm.evm_smart_wallet_client.EVMSmartWalletClient",
    "راديوس_واليتس_يفم_يفم_سمارت_واليت_كلينت_EVM_سمارت_واليت_كلينت_سيند_باتش_من_ترانساكتيونس": "radius_wallets.evm.evm_smart_wallet_client.EVMSmartWalletClient.send_batch_of_transactions",
    "راديوس_واليتس_يفم_يفم_واليت_كلينت_EVM_واليت_كلينت": "radius_wallets.evm.evm_wallet_client.EVMWalletClient",
    "راديوس_واليتس_يفم_يفم_واليت_كلينت_EVM_واليت_كلينت_اقرأ": "radius_wallets.evm.evm_wallet_client.EVMWalletClient.read",
    "راديوس_واليتس_يفم_يفم_واليت_كلينت_EVM_واليت_كلينت_جلب_سلسلة": "radius_wallets.evm.evm_wallet_client.EVMWalletClient.get_chain",
    "راديوس_واليتس_يفم_يفم_واليت_كلينت_EVM_واليت_كلينت_ريسولف_ادريس": "radius_wallets.evm.evm_wallet_client.EVMWalletClient.resolve_address",
    "راديوس_واليتس_يفم_يفم_واليت_كلينت_EVM_واليت_كلينت_سيجن_تيبيد_بيانات": "radius_wallets.evm.evm_wallet_client.EVMWalletClient.sign_typed_data",
    "راديوس_واليتس_يفم_يفم_واليت_كلينت_EVM_واليت_كلينت_سيند_ترانساكتيون": "radius_wallets.evm.evm_wallet_client.EVMWalletClient.send_transaction",
}

RADIUS_AI_AGENT_SDK_WALLET_WEB3_CONSTS = {
}

IMPORT_MODULES = ['radius_wallets', 'radius_wallets.evm.evm_smart_wallet_client', 'radius_wallets.evm.evm_wallet_client', 'radius_wallets.evm.send_eth', 'radius_wallets.evm.types', 'radius_wallets.web3.wallet']
IMPORT_CHECK = r"(?<![\w.])(?:radius_wallets)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RADIUS_AI_AGENT_SDK_WALLET_WEB3_HELP = [
    "# radius_ai_agent_sdk_wallet_web3 - مكتبة radius_wallets للغة APL",
]

_RADIUS_AI_AGENT_SDK_WALLET_WEB3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _radius_ai_agent_sdk_wallet_web3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RADIUS_AI_AGENT_SDK_WALLET_WEB3_CONSTS:
        return RADIUS_AI_AGENT_SDK_WALLET_WEB3_CONSTS[word]
    if word in RADIUS_AI_AGENT_SDK_WALLET_WEB3_FUNCS:
        return RADIUS_AI_AGENT_SDK_WALLET_WEB3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RADIUS_AI_AGENT_SDK_WALLET_WEB3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RADIUS_AI_AGENT_SDK_WALLET_WEB3_TOKEN.sub(_radius_ai_agent_sdk_wallet_web3_replace, text)
