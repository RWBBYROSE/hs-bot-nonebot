import nonebot

from nonebot.adapters.qq import Adapter as QQAdapter

nonebot.init(
    fastapi_reload = False,
    async_mode = "auto",
    max_workers = 100
    )

driver = nonebot.get_driver()
driver.register_adapter(QQAdapter)

nonebot.load_builtin_plugins("echo")
nonebot.load_from_toml("pyproject.toml")

if __name__ == "__main__":
    nonebot.run()
