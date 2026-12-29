Last updated: 2026-12-02

# مكتبة solana للغة APL

عميل سولانا. كلمات عربية للغة APL تلف حزمة Python الحقيقية `solana`.

## التثبيت

```
عمار مكتبة تحميل solana
```

أو من داخل مشروعك:

```apl
استورد solana
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `solana`، فلازم تكون متسطبة:

```
pip install solana
```

## الكلمات اللي بتضيفها

**164 عنصراً عربياً** (الدوال: 119، الثوابت: 45).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سولانا_ربك_أنواع_RPC_خطأ` | `solana.rpc.types.RPCError` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت` | `solana.rpc.async_api.AsyncClient` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_أغلق` | `solana.rpc.async_api.AsyncClient.close` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_أول_افيلابل_بلوك` | `solana.rpc.async_api.AsyncClient.get_first_available_block` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_اكاونت_معلومات` | `solana.rpc.async_api.AsyncClient.get_account_info` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_اكاونت_معلومات_جسون_بارسيد` | `solana.rpc.async_api.AsyncClient.get_account_info_json_parsed` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_بالانك` | `solana.rpc.async_api.AsyncClient.get_balance` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_بروجرام_اكاونتس` | `solana.rpc.async_api.AsyncClient.get_program_accounts` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_بروجرام_اكاونتس_جسون_بارسيد` | `solana.rpc.async_api.AsyncClient.get_program_accounts_json_parsed` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_بلوك` | `solana.rpc.async_api.AsyncClient.get_block` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_بلوك_كوميتمينت` | `solana.rpc.async_api.AsyncClient.get_block_commitment` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_بلوك_هيغت` | `solana.rpc.async_api.AsyncClient.get_block_height` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_بلوك_وقت` | `solana.rpc.async_api.AsyncClient.get_block_time` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_بلوكس` | `solana.rpc.async_api.AsyncClient.get_blocks` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_ترانساكتيون` | `solana.rpc.async_api.AsyncClient.get_transaction` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_ترانساكتيون_عدد` | `solana.rpc.async_api.AsyncClient.get_transaction_count` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_توكين_اكاونت_بالانك` | `solana.rpc.async_api.AsyncClient.get_token_account_balance` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_توكين_اكاونتس_حسب_ديليجات` | `solana.rpc.async_api.AsyncClient.get_token_accounts_by_delegate` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_توكين_اكاونتس_حسب_ديليجات_جسون_بارسيد` | `solana.rpc.async_api.AsyncClient.get_token_accounts_by_delegate_json_parsed` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_توكين_اكاونتس_حسب_ونير` | `solana.rpc.async_api.AsyncClient.get_token_accounts_by_owner` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_توكين_اكاونتس_حسب_ونير_جسون_بارسيد` | `solana.rpc.async_api.AsyncClient.get_token_accounts_by_owner_json_parsed` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_توكين_سوبلي` | `solana.rpc.async_api.AsyncClient.get_token_supply` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_توكين_لارجيست_اكاونتس` | `solana.rpc.async_api.AsyncClient.get_token_largest_accounts` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_جينيسيس_هاش` | `solana.rpc.async_api.AsyncClient.get_genesis_hash` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_ريسينت_بريوريتيزاتيون_فيس` | `solana.rpc.async_api.AsyncClient.get_recent_prioritization_fees` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_ريسينت_بيرفورمانك_سامبليس` | `solana.rpc.async_api.AsyncClient.get_recent_performance_samples` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_سلوت` | `solana.rpc.async_api.AsyncClient.get_slot` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_سلوت_ليدير` | `solana.rpc.async_api.AsyncClient.get_slot_leader` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_سلوت_ليديرس` | `solana.rpc.async_api.AsyncClient.get_slot_leaders` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_سوبلي` | `solana.rpc.async_api.AsyncClient.get_supply` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_سيجناتور_ستاتوسيس` | `solana.rpc.async_api.AsyncClient.get_signature_statuses` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_سيجناتوريس_فور_ادريس` | `solana.rpc.async_api.AsyncClient.get_signatures_for_address` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_فوت_اكاونتس` | `solana.rpc.async_api.AsyncClient.get_vote_accounts` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_في_فور_ميساج` | `solana.rpc.async_api.AsyncClient.get_fee_for_message` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_فيرسيون` | `solana.rpc.async_api.AsyncClient.get_version` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_كلوستير_نوديس` | `solana.rpc.async_api.AsyncClient.get_cluster_nodes` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_لاتيست_بلوكهاش` | `solana.rpc.async_api.AsyncClient.get_latest_blockhash` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_لارجيست_اكاونتس` | `solana.rpc.async_api.AsyncClient.get_largest_accounts` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_ليدير_ستشيدول` | `solana.rpc.async_api.AsyncClient.get_leader_schedule` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_مولتيبل_اكاونتس` | `solana.rpc.async_api.AsyncClient.get_multiple_accounts` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_مولتيبل_اكاونتس_جسون_بارسيد` | `solana.rpc.async_api.AsyncClient.get_multiple_accounts_json_parsed` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_مينيموم_بالانك_فور_رينت_يكسيمبتيون` | `solana.rpc.async_api.AsyncClient.get_minimum_balance_for_rent_exemption` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_مينيموم_ليدجير_سلوت` | `solana.rpc.async_api.AsyncClient.get_minimum_ledger_slot` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_يبوتش_ستشيدول` | `solana.rpc.async_api.AsyncClient.get_epoch_schedule` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_يبوتش_معلومات` | `solana.rpc.async_api.AsyncClient.get_epoch_info` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_يدينتيتي` | `solana.rpc.async_api.AsyncClient.get_identity` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_ينفلاتيون_جوفيرنور` | `solana.rpc.async_api.AsyncClient.get_inflation_governor` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_ينفلاتيون_ريوارد` | `solana.rpc.async_api.AsyncClient.get_inflation_reward` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_جلب_ينفلاتيون_معدل` | `solana.rpc.async_api.AsyncClient.get_inflation_rate` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_ريكويست_يردروب` | `solana.rpc.async_api.AsyncClient.request_airdrop` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_سيمولات_ترانساكتيون` | `solana.rpc.async_api.AsyncClient.simulate_transaction` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_سيند_ترانساكتيون` | `solana.rpc.async_api.AsyncClient.send_transaction` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_سيند_راو_ترانساكتيون` | `solana.rpc.async_api.AsyncClient.send_raw_transaction` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_سيند_ربك_ريكويست` | `solana.rpc.async_api.AsyncClient.send_rpc_request` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_فاليداتور_يكسيت` | `solana.rpc.async_api.AsyncClient.validator_exit` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_كونفيرم_ترانساكتيون` | `solana.rpc.async_api.AsyncClient.confirm_transaction` | دالة |
| `سولانا_ربك_اسينك_ابي_اسينك_كلينت_يس_كونيكتيد` | `solana.rpc.async_api.AsyncClient.is_connected` | دالة |
| `سولانا_ربك_اسينك_هتب_بروفيدير_اسينك_HTTP_بروفيدير` | `solana.rpc.async_http_provider.AsyncHTTPProvider` | دالة |
| `سولانا_ربك_اسينك_هتب_بروفيدير_اسينك_HTTP_بروفيدير_أغلق` | `solana.rpc.async_http_provider.AsyncHTTPProvider.close` | دالة |
| `سولانا_ربك_اسينك_هتب_بروفيدير_اسينك_HTTP_بروفيدير_ماك_ريكويست` | `solana.rpc.async_http_provider.AsyncHTTPProvider.make_request` | دالة |
| `سولانا_ربك_اسينك_هتب_بروفيدير_جلب_افتراضي_يندبوينت` | `solana.rpc.async_http_provider.get_default_endpoint` | دالة |
| `سولانا_ربك_جسونربك_افتراضي_جسونربك_خطأ_بارسير` | `solana.rpc.jsonrpc.default_jsonrpc_error_parser` | دالة |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_بارسير` | `solana.rpc.jsonrpc.JsonRpcErrorParser` | دالة |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود` | `solana.rpc.jsonrpc.JsonRpcErrorCode` | دالة |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_وبجيكت` | `solana.rpc.jsonrpc.JsonRpcErrorObject` | دالة |
| `سولانا_ربك_جسونربك_جسون_ربك_ريسبونس_ينفيلوب` | `solana.rpc.jsonrpc.JsonRpcResponseEnvelope` | دالة |
| `سولانا_ربك_جسونربك_جسون_ربك_ريسبونس_ينفيلوب_ونوراب_نتيجة` | `solana.rpc.jsonrpc.JsonRpcResponseEnvelope.unwrap_result` | دالة |
| `سولانا_ربك_جسونربك_جسون_ربك_ريكويست` | `solana.rpc.jsonrpc.JsonRpcRequest` | دالة |
| `سولانا_ربك_جسونربك_جسون_ربك_ريكويست_إلى_جسون` | `solana.rpc.jsonrpc.JsonRpcRequest.to_json` | دالة |
| `سولانا_ربك_جسونربك_جسون_ربك_ريكويست_سيرياليزير` | `solana.rpc.jsonrpc.JsonRpcRequestSerializer` | دالة |
| `سولانا_ربك_جسونربك_جسون_ربك_ريكويست_سيرياليزير_إلى_جسون` | `solana.rpc.jsonrpc.JsonRpcRequestSerializer.to_json` | دالة |
| `سولانا_ربك_جسونربك_سولانا_جسون_ربك_خطأ` | `solana.rpc.jsonrpc.SolanaJsonRpcError` | دالة |
| `سولانا_ربك_جسونربك_سولانا_جسون_ربك_خطأ_إلى_جسون` | `solana.rpc.jsonrpc.SolanaJsonRpcError.to_json` | دالة |
| `سولانا_ربك_جسونربك_سولانا_جسون_ربك_خطأ_فروم_خطأ_وبجيكت` | `solana.rpc.jsonrpc.SolanaJsonRpcError.from_error_object` | دالة |
| `سولانا_ربك_كور_RPC_استثناء` | `solana.rpc.core.RPCException` | دالة |
| `سولانا_ربك_كور_RPC_نو_نتيجة_استثناء` | `solana.rpc.core.RPCNoResultException` | دالة |
| `سولانا_ربك_كور_ترانساكتيون_منتهي_بلوكهيغت_يكسيديد_خطأ` | `solana.rpc.core.TransactionExpiredBlockheightExceededError` | دالة |
| `سولانا_ربك_كور_ونكونفيرميد_تكس_خطأ` | `solana.rpc.core.UnconfirmedTxError` | دالة |
| `سولانا_ربك_كوميتمينت_جلب_كوميتمينت_سكور` | `solana.rpc.commitment.get_commitment_score` | دالة |
| `سولانا_ربك_كوميتمينت_كوميتمينت` | `solana.rpc.commitment.Commitment` | دالة |
| `سولانا_ربك_كوميتمينت_كوميتمينت_كومباراتور` | `solana.rpc.commitment.commitment_comparator` | دالة |
| `سولانا_ربك_موديلس_بيانات_شريحة_وبتس` | `solana.rpc.models.DataSliceOpts` | دالة |
| `سولانا_ربك_موديلس_تكس_وبتس` | `solana.rpc.models.TxOpts` | دالة |
| `سولانا_ربك_موديلس_توكين_اكاونت_وبتس` | `solana.rpc.models.TokenAccountOpts` | دالة |
| `سولانا_ربك_موديلس_كلوستير_ورلس` | `solana.rpc.models.ClusterUrls` | دالة |
| `سولانا_ربك_موديلس_ميمكمب_وبتس` | `solana.rpc.models.MemcmpOpts` | دالة |
| `سولانا_ربك_موديلس_يندبوينت` | `solana.rpc.models.Endpoint` | دالة |
| `سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون` | `solana.rpc.websocket_api.Subscription` | دالة |
| `سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون_كيند` | `solana.rpc.websocket_api.SubscriptionKind` | دالة |
| `سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت` | `solana.rpc.websocket_api.SolanaWsClient` | دالة |
| `سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_أغلق` | `solana.rpc.websocket_api.SolanaWsClient.close` | دالة |
| `سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_اكاونت_سوبسكريب` | `solana.rpc.websocket_api.SolanaWsClient.account_subscribe` | دالة |
| `سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_بروجرام_سوبسكريب` | `solana.rpc.websocket_api.SolanaWsClient.program_subscribe` | دالة |
| `سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_بلوك_سوبسكريب` | `solana.rpc.websocket_api.SolanaWsClient.block_subscribe` | دالة |
| `سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_روت_سوبسكريب` | `solana.rpc.websocket_api.SolanaWsClient.root_subscribe` | دالة |
| `سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_ريكف` | `solana.rpc.websocket_api.SolanaWsClient.recv` | دالة |
| `سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_سلوت_سوبسكريب` | `solana.rpc.websocket_api.SolanaWsClient.slot_subscribe` | دالة |
| `سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_سلوتس_وبداتيس_سوبسكريب` | `solana.rpc.websocket_api.SolanaWsClient.slots_updates_subscribe` | دالة |
| `سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_سيجناتور_سوبسكريب` | `solana.rpc.websocket_api.SolanaWsClient.signature_subscribe` | دالة |
| `سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_فوت_سوبسكريب` | `solana.rpc.websocket_api.SolanaWsClient.vote_subscribe` | دالة |
| `سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_كونيكت` | `solana.rpc.websocket_api.SolanaWsClient.connect` | دالة |
| `سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_لوجس_سوبسكريب` | `solana.rpc.websocket_api.SolanaWsClient.logs_subscribe` | دالة |
| `سولانا_ربك_ويبسوكيت_ابي_سولانا_وس_كلينت_ونسوبسكريب` | `solana.rpc.websocket_api.SolanaWsClient.unsubscribe` | دالة |
| `سولانا_ربك_ويبسوكيت_ابي_سيجناتور_ريسيفيد_نوتيفيكاتيون` | `solana.rpc.websocket_api.SignatureReceivedNotification` | دالة |
| `سولانا_ربك_ويبسوكيت_ابي_كونيكتيون_حالة` | `solana.rpc.websocket_api.ConnectionState` | دالة |
| `سولانا_ربك_ويبسوكيت_ابي_وفيرفلو_بوليسي` | `solana.rpc.websocket_api.OverflowPolicy` | دالة |
| `سولانا_ربك_ويبسوكيت_ابي_ونسوبسكريب_خطأ` | `solana.rpc.websocket_api.UnsubscribeError` | دالة |
| `سولانا_فوت_بروجرام_ويثدراو_فروم_فوت_اكاونت` | `solana.vote_program.withdraw_from_vote_account` | دالة |
| `سولانا_موديلس_ويثدراو_فروم_فوت_اكاونت_بارامس` | `solana.models.WithdrawFromVoteAccountParams` | دالة |
| `سولانا_وتيلس_سيكوريتي_تكست_بارس_سيكوريتي_تكست` | `solana.utils.security_txt.parse_security_txt` | دالة |
| `سولانا_وتيلس_سيكوريتي_تكست_سيكوريتي_تكست` | `solana.utils.security_txt.SecurityTxt` | دالة |
| `سولانا_وتيلس_سيكوريتي_تكست_نو_سيكوريتي_تكست_فاوند_خطأ` | `solana.utils.security_txt.NoSecurityTxtFoundError` | دالة |
| `سولانا_وتيلس_فاليدات_فاليدات_ينستروكتيون_مفاتيح` | `solana.utils.validate.validate_instruction_keys` | دالة |
| `سولانا_وتيلس_فاليدات_فاليدات_ينستروكتيون_نوع` | `solana.utils.validate.validate_instruction_type` | دالة |
| `سولانا_وتيلس_كلوستير_كلوستير_ابي_ورل` | `solana.utils.cluster.cluster_api_url` | دالة |
| `سولانا_يكسيبتيونس_سولانا_استثناء_أساس` | `solana.exceptions.SolanaExceptionBase` | دالة |
| `سولانا_يكسيبتيونس_سولانا_ربك_استثناء` | `solana.exceptions.SolanaRpcException` | دالة |
| `سولانا_يكسيبتيونس_هاندل_اسينك_يكسيبتيونس` | `solana.exceptions.handle_async_exceptions` | دالة |
| `سولانا_يكسيبتيونس_هاندل_يكسيبتيونس` | `solana.exceptions.handle_exceptions` | دالة |
| `سولانا_ربك_اسينك_هتب_بروفيدير_افتراضي_MAX_ترانسبورت_ريتريس` | `solana.rpc.async_http_provider.DEFAULT_MAX_TRANSPORT_RETRIES` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_PARSE_ERROR` | `solana.rpc.jsonrpc.JsonRpcErrorCode.PARSE_ERROR` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_SCAN_ERROR` | `solana.rpc.jsonrpc.JsonRpcErrorCode.SCAN_ERROR` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_BLOCK_NOT_افيلابل` | `solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_BLOCK_NOT_AVAILABLE` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_BLOCK_ستاتوس_NOT_افيلابل_YET` | `solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_BLOCK_STATUS_NOT_AVAILABLE_YET` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_BLOCK_كلينيد_UP` | `solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_BLOCK_CLEANED_UP` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_EPOCH_ريواردس_بيريود_اكتيف` | `solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_EPOCH_REWARDS_PERIOD_ACTIVE` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_KEY_يكسكلوديد_FROM_سيكونداري_INDEX` | `solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_KEY_EXCLUDED_FROM_SECONDARY_INDEX` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_LONG_TERM_ستوراج_SLOT_سكيبيد` | `solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_LONG_TERM_STORAGE_SLOT_SKIPPED` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_LONG_TERM_ستوراج_ونريتشابل` | `solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_LONG_TERM_STORAGE_UNREACHABLE` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_MIN_كونتيكست_SLOT_NOT_ريتشيد` | `solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_MIN_CONTEXT_SLOT_NOT_REACHED` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_NODE_ونهيلثي` | `solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_NODE_UNHEALTHY` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_NO_SLOT_هيستوري` | `solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_NO_SLOT_HISTORY` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_NO_سنابشوت` | `solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_NO_SNAPSHOT` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_SEND_ترانساكتيون_بريفليغت_فيلور` | `solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_SEND_TRANSACTION_PREFLIGHT_FAILURE` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_SLOT_NOT_EPOCH_باونداري` | `solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_SLOT_NOT_EPOCH_BOUNDARY` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_SLOT_سكيبيد` | `solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_SLOT_SKIPPED` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_ترانساكتيون_بريكومبيل_فيريفيكاتيون_فيلور` | `solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_TRANSACTION_PRECOMPILE_VERIFICATION_FAILURE` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_ترانساكتيون_سيجناتور_LEN_ميسماتش` | `solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_TRANSACTION_SIGNATURE_LEN_MISMATCH` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_ترانساكتيون_سيجناتور_فيريفيكاتيون_فيلور` | `solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_TRANSACTION_SIGNATURE_VERIFICATION_FAILURE` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_ترانساكتيون_هيستوري_NOT_افيلابل` | `solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_TRANSACTION_HISTORY_NOT_AVAILABLE` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_صفّي_ترانساكتيون_NOT_FOUND` | `solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_FILTER_TRANSACTION_NOT_FOUND` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_سيرفير_ERROR_ونسوبورتيد_ترانساكتيون_فيرسيون` | `solana.rpc.jsonrpc.JsonRpcErrorCode.SERVER_ERROR_UNSUPPORTED_TRANSACTION_VERSION` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_ميثود_NOT_FOUND` | `solana.rpc.jsonrpc.JsonRpcErrorCode.METHOD_NOT_FOUND` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_ينتيرنال_ERROR` | `solana.rpc.jsonrpc.JsonRpcErrorCode.INTERNAL_ERROR` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_ينفاليد_بارامس` | `solana.rpc.jsonrpc.JsonRpcErrorCode.INVALID_PARAMS` | ثابت |
| `سولانا_ربك_جسونربك_جسون_ربك_خطأ_كود_ينفاليد_ريكويست` | `solana.rpc.jsonrpc.JsonRpcErrorCode.INVALID_REQUEST` | ثابت |
| `سولانا_ربك_كوميتمينت_كوميتمينت_بروسيسيد` | `solana.rpc.commitment.Commitment.PROCESSED` | ثابت |
| `سولانا_ربك_كوميتمينت_كوميتمينت_فيناليزيد` | `solana.rpc.commitment.Commitment.FINALIZED` | ثابت |
| `سولانا_ربك_كوميتمينت_كوميتمينت_كونفيرميد` | `solana.rpc.commitment.Commitment.CONFIRMED` | ثابت |
| `سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون_كيند_BLOCK` | `solana.rpc.websocket_api.SubscriptionKind.BLOCK` | ثابت |
| `سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون_كيند_LOGS` | `solana.rpc.websocket_api.SubscriptionKind.LOGS` | ثابت |
| `سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون_كيند_ROOT` | `solana.rpc.websocket_api.SubscriptionKind.ROOT` | ثابت |
| `سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون_كيند_SLOT` | `solana.rpc.websocket_api.SubscriptionKind.SLOT` | ثابت |
| `سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون_كيند_SLOTS_وبداتيس` | `solana.rpc.websocket_api.SubscriptionKind.SLOTS_UPDATES` | ثابت |
| `سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون_كيند_VOTE` | `solana.rpc.websocket_api.SubscriptionKind.VOTE` | ثابت |
| `سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون_كيند_اكاونت` | `solana.rpc.websocket_api.SubscriptionKind.ACCOUNT` | ثابت |
| `سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون_كيند_بروجرام` | `solana.rpc.websocket_api.SubscriptionKind.PROGRAM` | ثابت |
| `سولانا_ربك_ويبسوكيت_ابي_سوبسكريبتيون_كيند_سيجناتور` | `solana.rpc.websocket_api.SubscriptionKind.SIGNATURE` | ثابت |
| `سولانا_ربك_ويبسوكيت_ابي_وفيرفلو_بوليسي_DROP_نيويست` | `solana.rpc.websocket_api.OverflowPolicy.DROP_NEWEST` | ثابت |
| `سولانا_ربك_ويبسوكيت_ابي_وفيرفلو_بوليسي_DROP_ولديست` | `solana.rpc.websocket_api.OverflowPolicy.DROP_OLDEST` | ثابت |
| `سولانا_ربك_ويبسوكيت_ابي_وفيرفلو_بوليسي_RAISE` | `solana.rpc.websocket_api.OverflowPolicy.RAISE` | ثابت |
| `سولانا_كونستانتس_لامبورتس_PER_SOL` | `solana.constants.LAMPORTS_PER_SOL` | ثابت |
| `سولانا_وتيلس_سيكوريتي_تكست_فوتير` | `solana.utils.security_txt.FOOTER` | ثابت |
| `سولانا_وتيلس_سيكوريتي_تكست_هيدير` | `solana.utils.security_txt.HEADER` | ثابت |
