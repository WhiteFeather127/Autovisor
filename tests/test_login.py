import unittest

from modules.login import (
    LOGIN_PASSWORD_SELECTOR,
    LOGIN_SUBMIT_SELECTOR,
    LOGIN_USERNAME_SELECTOR,
    is_login_page,
)
from modules.slider import image_to_display_point
from Autovisor import init_page


class LoginUrlTests(unittest.TestCase):
    def test_recognizes_current_and_legacy_login_hosts(self):
        self.assertTrue(is_login_page("https://login.zhihuishu.com/?origin=zhs"))
        self.assertTrue(is_login_page("https://passport.zhihuishu.com/login"))

    def test_rejects_authenticated_destination_hosts(self):
        self.assertFalse(is_login_page("https://www.zhihuishu.com/"))
        self.assertFalse(is_login_page("https://onlineweb.zhihuishu.com/"))

    def test_matches_login_center_form_controls(self):
        # 新版登录中心(login.zhihuishu.com)表单控件使用 Element Plus 结构。
        self.assertIn("input[name='username']", LOGIN_USERNAME_SELECTOR)
        self.assertIn("input[name='password']", LOGIN_PASSWORD_SELECTOR)
        self.assertIn(".btn-block__grandient_login", LOGIN_SUBMIT_SELECTOR)

    def test_keeps_legacy_login_form_controls(self):
        self.assertIn("#lUsername", LOGIN_USERNAME_SELECTOR)
        self.assertIn("input[name='mobile']", LOGIN_USERNAME_SELECTOR)
        self.assertIn("#lPassword", LOGIN_PASSWORD_SELECTOR)
        self.assertIn(".wall-sub-btn", LOGIN_SUBMIT_SELECTOR)

    def test_does_not_match_login_text_outside_the_hostname(self):
        self.assertFalse(is_login_page("https://example.com/login.zhihuishu.com"))

    def test_converts_opencv_point_to_display_coordinates(self):
        self.assertEqual(
            image_to_display_point((240, 120), 480, 240, 400, 200),
            (200, 100),
        )

    def test_browser_starts_maximized(self):
        args = init_page.__code__.co_consts
        self.assertIn("--start-maximized", args)
        self.assertIn("--window-position=0,0", args)
        self.assertIn(("viewport",), args)

    def test_init_page_keeps_page_visible(self):
        names = init_page.__code__.co_names
        self.assertIn("KEEP_VISIBLE_ARGS", names)
        self.assertIn("ANTI_HIDDEN_JS", names)


if __name__ == "__main__":
    unittest.main()
