import warnings
from config.loader import load_config

class BotValues:
  def __init__(self):
    pass

  def get_token(self):
    file = load_config()
    TOKEN = file["telegram"]["token"]  # pyright: ignore[reportIndexIssue]
    if not TOKEN:
      warnings.warn(
        f"[WARNING] {TOKEN} not found; Can't start the bot for Telegram\n",
        stacklevel=1,
      )
      return None
    return TOKEN
