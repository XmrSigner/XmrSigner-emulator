import xmrsigner.emulator.desktopDisplay as desktopDisplay
from os import path
import sys

from xmrsigner.models.settings import (
    Settings,
    CameraRotation,
    Setting
)


def is_executable() -> bool:
    return getattr(sys, 'frozen', False) and hasattr(sys, '_MEIPASS')


def get_path() -> str:
    if is_executable():
        return path.dirname(path.abspath(__file__))  # same path as the extracted script
    return path.dirname(path.dirname(path.abspath(__package__)))  # on directory up of the module


def get_file_path(file: str) -> str:
    return path.join(get_path(), file)


def get_executable_file_path() -> str:
    if is_executable():
        return path.dirname(path.abspath(sys.executable))  # same path as the extracted script
    return path.dirname(path.dirname(path.abspath(__package__)))  # on directory up of the module


desktopDisplay.CONFIG_FILE = path.join(
    get_executable_file_path(),
    'xmrsigner-emulator.yml'
)
desktopDisplay.SCREENSHOT_PATH = get_executable_file_path()
from xmrsigner.models.settings import Settings
from xmrsigner.models.settings_definition import (
    SettingsConstants,
    SettingsDefinition
)
settings = Settings.get_instance()
settings.set_value(
    Setting.CAMERA_ROTATION,
    CameraRotation.ROTATION__270
)  # fix camera rotation for emulator


from xmrsigner.controller import Controller
Controller.IS_EMULATOR = True
# Get the one and only Controller instance and start our main loop
Controller.get_instance().start()
