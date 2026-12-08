import unittest
from types import SimpleNamespace as N
from unittest.mock import AsyncMock, patch
from telegram.ext import ConversationHandler

from bot.handlers import brand, driver, start, info
from bot import branding


class LuxeTests(unittest.IsolatedAsyncioTestCase):
    def setup_context(self):
        return N(user_data={}, bot_data={}, bot=N(send_message=AsyncMock()))

    async def test_brand_goes_only_to_configured_telegram_group(self):
        ctx = self.setup_context()
        ctx.user_data = {'user_id': 10, 'user_full_name': '<User>', 'b_name': '<Name>',
                         'b_phone': '+998901234567', 'b_model': 'Cobalt',
                         'b_year': '2020', 'b_color': 'Oq', 'b_plate': '01A123BC'}
        with patch.object(brand, 'BRAND_GROUP', '-100123'):
            await brand._send_brand_to_group(ctx)
        ctx.bot.send_message.assert_awaited_once()
        args = ctx.bot.send_message.await_args.kwargs
        self.assertEqual(args['chat_id'], '-100123')
        self.assertIn('&lt;Name&gt;', args['text'])
        self.assertNotIn('reply_markup', args)
        self.assertEqual(ctx.bot_data, {})

    async def test_missing_driver_destination_does_not_collect_documents(self):
        ctx = self.setup_context()
        msg = N(reply_text=AsyncMock())
        with patch.object(driver, 'DRIVER_GROUPS', []):
            result = await driver.start_driver(N(message=msg), ctx)
        self.assertEqual(result, ConversationHandler.END)
        self.assertEqual(ctx.user_data, {})

    async def test_missing_office_photo_falls_back_to_text(self):
        msg = N(reply_text=AsyncMock(), reply_photo=AsyncMock())
        with patch.object(info.OFFICE_PHOTO.__class__, 'is_file', return_value=False):
            await info.show_office(N(message=msg), self.setup_context())
        msg.reply_text.assert_awaited_once()
        msg.reply_photo.assert_not_awaited()
        self.assertIn('LUXE TAXI', msg.reply_text.await_args.args[0])

    def test_unconfigured_contacts_have_no_other_park_details(self):
        text = branding.contact_text() + branding.office_text() + start.WELCOME_TEXT
        self.assertIn('LUXE TAXI', text)
        for old in ('LORD', 'HUMO', 'LEGENDA', 'wblord', '505909449'):
            self.assertNotIn(old, text)

    async def test_restart_restores_distinct_conversation_state(self):
        # Build the same persistent state machine used in the production entry.
        from bot import main
        class Builder:
            def __getattr__(self, name):
                if name == 'build':
                    return lambda: app
                return lambda *args, **kwargs: self
        app = N(add_handler=lambda handler, **kwargs: handlers.append(handler),
                add_error_handler=lambda handler: None, run_polling=lambda **kwargs: None)
        handlers = []
        with patch.object(main, 'BOT_TOKEN', '123:test'), \
             patch.object(main.Application, 'builder', return_value=Builder()), \
             patch.object(main, 'PicklePersistence'), \
             patch.object(main, 'HTTPXRequest'):
            main.main()
        conv = next(h for h in handlers if isinstance(h, ConversationHandler))
        self.assertTrue(conv.persistent)
        self.assertEqual(conv.name, 'application_form')
        self.assertIn(driver.PASSPORT_FRONT, conv.states)
        self.assertIn(brand.BRAND_PLATE, conv.states)
