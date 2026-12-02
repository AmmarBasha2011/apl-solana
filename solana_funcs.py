"""مولّد تلقائياً — مكتبة solana لـ APL.

عميل سولانا.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية solana، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SOLANA_FUNCS = {
    "سولانا_ربك_أنواع_RPC_خطأ": "solana.rpc.types.RPCError",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت": "solana.rpc.async_api.AsyncClient",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_أغلق": "solana.rpc.async_api.AsyncClient.close",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_أول_افيلابل_بلوك": "solana.rpc.async_api.AsyncClient.get_first_available_block",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_اكاونت_معلومات": "solana.rpc.async_api.AsyncClient.get_account_info",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_اكاونت_معلومات_جسون_بارسيد": "solana.rpc.async_api.AsyncClient.get_account_info_json_parsed",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_بالانك": "solana.rpc.async_api.AsyncClient.get_balance",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_بروجرام_اكاونتس": "solana.rpc.async_api.AsyncClient.get_program_accounts",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_بروجرام_اكاونتس_جسون_بارسيد": "solana.rpc.async_api.AsyncClient.get_program_accounts_json_parsed",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_بلوك": "solana.rpc.async_api.AsyncClient.get_block",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_بلوك_كوميتمينت": "solana.rpc.async_api.AsyncClient.get_block_commitment",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_بلوك_هيغت": "solana.rpc.async_api.AsyncClient.get_block_height",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_بلوك_وقت": "solana.rpc.async_api.AsyncClient.get_block_time",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_بلوكس": "solana.rpc.async_api.AsyncClient.get_blocks",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_ترانساكتيون": "solana.rpc.async_api.AsyncClient.get_transaction",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_ترانساكتيون_عدد": "solana.rpc.async_api.AsyncClient.get_transaction_count",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_توكين_اكاونت_بالانك": "solana.rpc.async_api.AsyncClient.get_token_account_balance",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_توكين_اكاونتس_حسب_ديليجات": "solana.rpc.async_api.AsyncClient.get_token_accounts_by_delegate",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_توكين_اكاونتس_حسب_ديليجات_جسون_بارسيد": "solana.rpc.async_api.AsyncClient.get_token_accounts_by_delegate_json_parsed",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_توكين_اكاونتس_حسب_ونير": "solana.rpc.async_api.AsyncClient.get_token_accounts_by_owner",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_توكين_اكاونتس_حسب_ونير_جسون_بارسيد": "solana.rpc.async_api.AsyncClient.get_token_accounts_by_owner_json_parsed",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_توكين_سوبلي": "solana.rpc.async_api.AsyncClient.get_token_supply",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_توكين_لارجيست_اكاونتس": "solana.rpc.async_api.AsyncClient.get_token_largest_accounts",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_جينيسيس_هاش": "solana.rpc.async_api.AsyncClient.get_genesis_hash",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_ريسينت_بريوريتيزاتيون_فيس": "solana.rpc.async_api.AsyncClient.get_recent_prioritization_fees",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_ريسينت_بيرفورمانك_سامبليس": "solana.rpc.async_api.AsyncClient.get_recent_performance_samples",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_سلوت": "solana.rpc.async_api.AsyncClient.get_slot",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_سلوت_ليدير": "solana.rpc.async_api.AsyncClient.get_slot_leader",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_سلوت_ليديرس": "solana.rpc.async_api.AsyncClient.get_slot_leaders",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_سوبلي": "solana.rpc.async_api.AsyncClient.get_supply",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_سيجناتور_ستاتوسيس": "solana.rpc.async_api.AsyncClient.get_signature_statuses",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_سيجناتوريس_فور_ادريس": "solana.rpc.async_api.AsyncClient.get_signatures_for_address",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_فوت_اكاونتس": "solana.rpc.async_api.AsyncClient.get_vote_accounts",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_في_فور_ميساج": "solana.rpc.async_api.AsyncClient.get_fee_for_message",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_فيرسيون": "solana.rpc.async_api.AsyncClient.get_version",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_كلوستير_نوديس": "solana.rpc.async_api.AsyncClient.get_cluster_nodes",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_لاتيست_بلوكهاش": "solana.rpc.async_api.AsyncClient.get_latest_blockhash",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_لارجيست_اكاونتس": "solana.rpc.async_api.AsyncClient.get_largest_accounts",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_ليدير_ستشيدول": "solana.rpc.async_api.AsyncClient.get_leader_schedule",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_مولتيبل_اكاونتس": "solana.rpc.async_api.AsyncClient.get_multiple_accounts",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_مولتيبل_اكاونتس_جسون_بارسيد": "solana.rpc.async_api.AsyncClient.get_multiple_accounts_json_parsed",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_مينيموم_بالانك_فور_رينت_يكسيمبتيون": "solana.rpc.async_api.AsyncClient.get_minimum_balance_for_rent_exemption",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_مينيموم_ليدجير_سلوت": "solana.rpc.async_api.AsyncClient.get_minimum_ledger_slot",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_يبوتش_ستشيدول": "solana.rpc.async_api.AsyncClient.get_epoch_schedule",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_يبوتش_معلومات": "solana.rpc.async_api.AsyncClient.get_epoch_info",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_يدينتيتي": "solana.rpc.async_api.AsyncClient.get_identity",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_ينفلاتيون_جوفيرنور": "solana.rpc.async_api.AsyncClient.get_inflation_governor",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_ينفلاتيون_ريوارد": "solana.rpc.async_api.AsyncClient.get_inflation_reward",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_ينفلاتيون_معدل": "solana.rpc.async_api.AsyncClient.get_inflation_rate",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_ريكويست_يردروب": "solana.rpc.async_api.AsyncClient.request_airdrop",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_سيمولات_ترانساكتيون": "solana.rpc.async_api.AsyncClient.simulate_transaction",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_سيند_ترانساكتيون": "solana.rpc.async_api.AsyncClient.send_transaction",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_سيند_راو_ترانساكتيون": "solana.rpc.async_api.AsyncClient.send_raw_transaction",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_سيند_ربك_ريكويست": "solana.rpc.async_api.AsyncClient.send_rpc_request",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_فاليداتور_يكسيت": "solana.rpc.async_api.AsyncClient.validator_exit",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_كونفيرم_ترانساكتيون": "solana.rpc.async_api.AsyncClient.confirm_transaction",
    "سولانا_ربك_اسينك_ابي_اسينك_كلينت_يس_كونيكتيد": "solana.rpc.async_api.AsyncClient.is_connected",
    "سولانا_ربك_اسينك_هتب_بروفيدير_اسينك_HTTP_بروفيدير": "solana.rpc.async_http_provider.AsyncHTTPProvider",
    "سولانا_ربك_اسينك_هتب_بروفيدير_اسينك_HTTP_بروفيدير_أغلق": "solana.rpc.async_http_provider.AsyncHTTPProvider.close",
    "سولانا_ربك_اسينك_هتب_بروفيدير_اسينك_HTTP_بروفيدير_ماك_ريكويست": "solana.rpc.async_http_provider.AsyncHTTPProvider.make_request",
    "سولانا_ربك_اسينك_هتب_بروفيدير_جلب_افتراضي_يندبوينت": "solana.rpc.async_http_provider.get_default_endpoint",
    "سولانا_ربك_جسونربك_افتراضي_جسونربك_خطأ_بارسير": "solana.rpc.jsonrpc.default_jsonrpc_error_parser",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_بارسير": "solana.rpc.jsonrpc.JsonRpcErrorParser",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود": "solana.rpc.jsonrpc.JsonRpcErrorCode",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_وبجيكت": "solana.rpc.jsonrpc.JsonRpcErrorObject",
    "سولانا_ربك_جسونربك_جسون_ربك_ريسبونس_ينفيلوب": "solana.rpc.jsonrpc.JsonRpcResponseEnvelope",
    "سولانا_ربك_جسونربك_جسون_ربك_ريسبونس_ينفيلوب_ونوراب_نتيجة": "solana.rpc.jsonrpc.JsonRpcResponseEnvelope.unwrap_result",
    "سولانا_ربك_جسونربك_جسون_ربك_ريكويست": "solana.rpc.jsonrpc.JsonRpcRequest",
    "سولانا_ربك_جسونربك_جسون_ربك_ريكويست_إلى_جسون": "solana.rpc.jsonrpc.JsonRpcRequest.to_json",
    "سولانا_ربك_جسونربك_جسون_ربك_ريكويست_سيرياليزير": "solana.rpc.jsonrpc.JsonRpcRequestSerializer",
    "سولانا_ربك_جسونربك_جسون_ربك_ريكويست_سيرياليزير_إلى_جسون": "solana.rpc.jsonrpc.JsonRpcRequestSerializer.to_json",
    "سولانا_ربك_جسونربك_سولانا_جسون_ربك_خطأ": "solana.rpc.jsonrpc.SolanaJsonRpcError",
    "سولانا_ربك_جسونربك_سولانا_جسون_ربك_خطأ_إلى_جسون": "solana.rpc.jsonrpc.SolanaJsonRpcError.to_json",
    "سولانا_ربك_جسونربك_سولانا_جسون_ربك_خطأ_فروم_خطأ_وبجيكت": "solana.rpc.jsonrpc.SolanaJsonRpcError.from_error_object",
    "سولانا_ربك_كور_RPC_استثناء": "solana.rpc.core.RPCException",
    "سولانا_ربك_كور_RPC_نو_نتيجة_استثناء": "solana.rpc.core.RPCNoResultException",
    "سولانا_ربك_كور_ترانساكتيون_منتهي_بلوكهيغت_يكسيديد_خطأ": "solana.rpc.core.TransactionExpiredBlockheightExceededError",
    "سولانا_ربك_كور_ونكونفيرميد_تكس_خطأ": "solana.rpc.core.UnconfirmedTxError",
    "سولانا_ربك_كوميتمينت_جلب_كوميتمينت_سكور": "solana.rpc.commitment.get_commitment_score",
    "سولانا_ربك_كوميتمينت_كوميتمينت": "solana.rpc.commitment.Commitment",
    "سولانا_ربك_كوميتمينت_كوميتمينت_كومباراتور": "solana.rpc.commitment.commitment_comparator",
    "سولانا_ربك_موديلس_بيانات_شريحة_وبتس": "solana.rpc.models.DataSliceOpts",
    "سولانا_ربك_موديلس_تكس_وبتس": "solana.rpc.models.TxOpts",
    "سولانا_ربك_موديلس_توكين_اكاونت_وبتس": "solana.rpc.models.TokenAccountOpts",
    "سولانا_ربك_موديلس_كلوستير_ورلس": "solana.rpc.models.ClusterUrls",
    "سولانا_ربك_موديلس_ميمكمب_وبتس": "solana.rpc.models.MemcmpOpts",
    "سولانا_ربك_موديلس_يندبوينت": "solana.rpc.models.Endpoint",
    "سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون": "solana.rpc.websocket_api.Subscription",
    "سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون_كيند": "solana.rpc.websocket_api.SubscriptionKind",
    "سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت": "solana.rpc.websocket_api.SolanaWsClient",
    "سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_أغلق": "solana.rpc.websocket_api.SolanaWsClient.close",
    "سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_اكاونت_سوبسكريب": "solana.rpc.websocket_api.SolanaWsClient.account_subscribe",
    "سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_بروجرام_سوبسكريب": "solana.rpc.websocket_api.SolanaWsClient.program_subscribe",
    "سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_بلوك_سوبسكريب": "solana.rpc.websocket_api.SolanaWsClient.block_subscribe",
    "سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_روت_سوبسكريب": "solana.rpc.websocket_api.SolanaWsClient.root_subscribe",
    "سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_ريكف": "solana.rpc.websocket_api.SolanaWsClient.recv",
    "سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_سلوت_سوبسكريب": "solana.rpc.websocket_api.SolanaWsClient.slot_subscribe",
    "سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_سلوتس_وبداتيس_سوبسكريب": "solana.rpc.websocket_api.SolanaWsClient.slots_updates_subscribe",
    "سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_سيجناتور_سوبسكريب": "solana.rpc.websocket_api.SolanaWsClient.signature_subscribe",
    "سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_فوت_سوبسكريب": "solana.rpc.websocket_api.SolanaWsClient.vote_subscribe",
    "سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_كونيكت": "solana.rpc.websocket_api.SolanaWsClient.connect",
    "سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_لوجس_سوبسكريب": "solana.rpc.websocket_api.SolanaWsClient.logs_subscribe",
    "سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_ونسوبسكريب": "solana.rpc.websocket_api.SolanaWsClient.unsubscribe",
    "سولانا_ربك_ويبسوكيت_ابي_سيجناتور_ريسيفيد_نوتيفيكاتيون": "solana.rpc.websocket_api.SignatureReceivedNotification",
    "سولانا_ربك_ويبسوكيت_ابي_كونيكتيون_حالة": "solana.rpc.websocket_api.ConnectionState",
    "سولانا_ربك_ويبسوكيت_ابي_وفيرفلو_بوليسي": "solana.rpc.websocket_api.OverflowPolicy",
    "سولانا_ربك_ويبسوكيت_ابي_ونسوبسكريب_خطأ": "solana.rpc.websocket_api.UnsubscribeError",
    "سولانا_فوت_بروجرام_ويثدراو_فروم_فوت_اكاونت": "solana.vote_program.withdraw_from_vote_account",
    "سولانا_موديلس_ويثدراو_فروم_فوت_اكاونت_بارامس": "solana.models.WithdrawFromVoteAccountParams",
    "سولانا_وتيلس_سيكوريتي_تكست_بارس_سيكوريتي_تكست": "solana.utils.security_txt.parse_security_txt",
    "سولانا_وتيلس_سيكوريتي_تكست_سيكوريتي_تكست": "solana.utils.security_txt.SecurityTxt",
    "سولانا_وتيلس_سيكوريتي_تكست_نو_سيكوريتي_تكست_فاوند_خطأ": "solana.utils.security_txt.NoSecurityTxtFoundError",
    "سولانا_وتيلس_فاليدات_فاليدات_ينستروكتيون_مفاتيح": "solana.utils.validate.validate_instruction_keys",
    "سولانا_وتيلس_فاليدات_فاليدات_ينستروكتيون_نوع": "solana.utils.validate.validate_instruction_type",
    "سولانا_وتيلس_كلوستير_كلوستير_ابي_ورل": "solana.utils.cluster.cluster_api_url",
    "سولانا_يكسيبتيونس_سولانا_استثناء_أساس": "solana.exceptions.SolanaExceptionBase",
    "سولانا_يكسيبتيونس_سولانا_ربك_استثناء": "solana.exceptions.SolanaRpcException",
    "سولانا_يكسيبتيونس_هاندل_اسينك_يكسيبتيونس": "solana.exceptions.handle_async_exceptions",
    "سولانا_يكسيبتيونس_هاندل_يكسيبتيونس": "solana.exceptions.handle_exceptions",
}

SOLANA_CONSTS = {
    "سولانا_ربك_اسينك_هتب_بروفيدير_افتراضي_MAX_ترانسبورت_ريتريس": "solana.rpc.async_http_provider.DEFAULT_MAX_TRANSPORT_RETRIES",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_PARSE_ERROR": "solana.rpc.jsonrpc.JsonRpcErrorCode.PARSE_ERROR",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_SCAN_ERROR": "solana.rpc.jsonrpc.JsonRpcErrorCode.SCAN_ERROR",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_BLOCK_NOT_افيلابل": "solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_BLOCK_NOT_AVAILABLE",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_BLOCK_ستاتوس_NOT_افيلابل_YET": "solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_BLOCK_STATUS_NOT_AVAILABLE_YET",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_BLOCK_كلينيد_UP": "solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_BLOCK_CLEANED_UP",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_EPOCH_ريواردس_بيريود_اكتيف": "solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_EPOCH_REWARDS_PERIOD_ACTIVE",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_KEY_يكسكلوديد_FROM_سيكونداري_INDEX": "solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_KEY_EXCLUDED_FROM_SECONDARY_INDEX",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_LONG_TERM_ستوراج_SLOT_سكيبيد": "solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_LONG_TERM_STORAGE_SLOT_SKIPPED",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_LONG_TERM_ستوراج_ونريتشابل": "solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_LONG_TERM_STORAGE_UNREACHABLE",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_MIN_كونتيكست_SLOT_NOT_ريتشيد": "solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_MIN_CONTEXT_SLOT_NOT_REACHED",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_NODE_ونهيلثي": "solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_NODE_UNHEALTHY",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_NO_SLOT_هيستوري": "solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_NO_SLOT_HISTORY",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_NO_سنابشوت": "solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_NO_SNAPSHOT",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_SEND_ترانساكتيون_بريفليغت_فيلور": "solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_SEND_TRANSACTION_PREFLIGHT_FAILURE",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_SLOT_NOT_EPOCH_باونداري": "solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_SLOT_NOT_EPOCH_BOUNDARY",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_SLOT_سكيبيد": "solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_SLOT_SKIPPED",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_ترانساكتيون_بريكومبيل_فيريفيكاتيون_فيلور": "solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_TRANSACTION_PRECOMPILE_VERIFICATION_FAILURE",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_ترانساكتيون_سيجناتور_LEN_ميسماتش": "solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_TRANSACTION_SIGNATURE_LEN_MISMATCH",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_ترانساكتيون_سيجناتور_فيريفيكاتيون_فيلور": "solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_TRANSACTION_SIGNATURE_VERIFICATION_FAILURE",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_ترانساكتيون_هيستوري_NOT_افيلابل": "solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_TRANSACTION_HISTORY_NOT_AVAILABLE",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_صفّي_ترانساكتيون_NOT_FOUND": "solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_FILTER_TRANSACTION_NOT_FOUND",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_ونسوبورتيد_ترانساكتيون_فيرسيون": "solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_UNSUPPORTED_TRANSACTION_VERSION",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_ميثود_NOT_FOUND": "solana.rpc.jsonrpc.JsonRpcErrorCode.METHOD_NOT_FOUND",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_ينتيرنال_ERROR": "solana.rpc.jsonrpc.JsonRpcErrorCode.INTERNAL_ERROR",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_ينفاليد_بارامس": "solana.rpc.jsonrpc.JsonRpcErrorCode.INVALID_PARAMS",
    "سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_ينفاليد_ريكويست": "solana.rpc.jsonrpc.JsonRpcErrorCode.INVALID_REQUEST",
    "سولانا_ربك_كوميتمينت_كوميتمينت_بروسيسيد": "solana.rpc.commitment.Commitment.PROCESSED",
    "سولانا_ربك_كوميتمينت_كوميتمينت_فيناليزيد": "solana.rpc.commitment.Commitment.FINALIZED",
    "سولانا_ربك_كوميتمينت_كوميتمينت_كونفيرميد": "solana.rpc.commitment.Commitment.CONFIRMED",
    "سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون_كيند_BLOCK": "solana.rpc.websocket_api.SubscriptionKind.BLOCK",
    "سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون_كيند_LOGS": "solana.rpc.websocket_api.SubscriptionKind.LOGS",
    "سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون_كيند_ROOT": "solana.rpc.websocket_api.SubscriptionKind.ROOT",
    "سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون_كيند_SLOT": "solana.rpc.websocket_api.SubscriptionKind.SLOT",
    "سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون_كيند_SLOTS_وبداتيس": "solana.rpc.websocket_api.SubscriptionKind.SLOTS_UPDATES",
    "سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون_كيند_VOTE": "solana.rpc.websocket_api.SubscriptionKind.VOTE",
    "سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون_كيند_اكاونت": "solana.rpc.websocket_api.SubscriptionKind.ACCOUNT",
    "سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون_كيند_بروجرام": "solana.rpc.websocket_api.SubscriptionKind.PROGRAM",
    "سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون_كيند_سيجناتور": "solana.rpc.websocket_api.SubscriptionKind.SIGNATURE",
    "سولانا_ربك_ويبسوكيت_ابي_وفيرفلو_بوليسي_DROP_نيويست": "solana.rpc.websocket_api.OverflowPolicy.DROP_NEWEST",
    "سولانا_ربك_ويبسوكيت_ابي_وفيرفلو_بوليسي_DROP_ولديست": "solana.rpc.websocket_api.OverflowPolicy.DROP_OLDEST",
    "سولانا_ربك_ويبسوكيت_ابي_وفيرفلو_بوليسي_RAISE": "solana.rpc.websocket_api.OverflowPolicy.RAISE",
    "سولانا_كونستانتس_لامبورتس_PER_SOL": "solana.constants.LAMPORTS_PER_SOL",
    "سولانا_وتيلس_سيكوريتي_تكست_فوتير": "solana.utils.security_txt.FOOTER",
    "سولانا_وتيلس_سيكوريتي_تكست_هيدير": "solana.utils.security_txt.HEADER",
}

IMPORT_MODULES = ['solana', 'solana.constants', 'solana.exceptions', 'solana.models', 'solana.rpc.async_api', 'solana.rpc.async_http_provider', 'solana.rpc.commitment', 'solana.rpc.core', 'solana.rpc.jsonrpc', 'solana.rpc.models', 'solana.rpc.types', 'solana.rpc.websocket_api', 'solana.utils.cluster', 'solana.utils.security_txt', 'solana.utils.validate', 'solana.vote_program']
IMPORT_CHECK = r"(?<![\w.])(?:solana)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SOLANA_HELP = [
    "# solana - عميل سولانا",
]

_SOLANA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _solana_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SOLANA_CONSTS:
        return SOLANA_CONSTS[word]
    if word in SOLANA_FUNCS:
        return SOLANA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SOLANA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SOLANA_TOKEN.sub(_solana_replace, text)
