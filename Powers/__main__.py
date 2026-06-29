import asyncio
import os
from platform import system

from Powers import LOGGER
from Powers.bot_class import Gojo

if __name__ == "__main__":
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    if system() == "Windows":
        LOGGER.info("Windows system detected thus not installing uvloop")
    else:
        try:
            import uvloop
            uvloop.install()
            LOGGER.info("uvloop installed successfully")
        except ImportError:
            LOGGER.info("uvloop not found, continuing with standard event loop")
        except Exception as e:
            LOGGER.info(f"Failed to install uvloop: {e}, continuing with standard event loop")
    Gojo().run()
