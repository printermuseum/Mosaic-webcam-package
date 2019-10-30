import os
from subprocess import call
try:
    from ruamel.yaml import YAML
except ImportError:
    from ruamel.yaml.main import YAML
from dotenv import load_dotenv
yaml = YAML(typ="safe")


class Webcam():
    def __init__(self, plugin):
        self._logger = plugin._logger
        self._plugin_manager = plugin._plugin_manager
        self._identifier = plugin._identifier
        self.installed = False
        self.isHubS = self.determineHubVersion()
        self._settings = plugin._settings

    def determineHubVersion(self):
        hub_file_path = os.path.expanduser('~') + "/.mosaicdata/canvas-hub-data.yml"

        if os.path.exists(hub_file_path):
            hub_data = open(hub_file_path, "r")
            hub_yaml = yaml.load(hub_data)
            hub_data.close()

            hub_rank = hub_yaml["versions"]["global"]
            if hub_rank == "0.2.0":
                return True
        return False

    def checkWebcamFlag(self):
        webcam_flag_path = "/home/pi/.mosaicdata/webcam_flag"
        return os.path.isfile(webcam_flag_path)

    def updateUI(self, data):
        self._logger.info("Updating UI: %s" % data["command"])
        self._plugin_manager.send_plugin_message(self._identifier, data)

    def updateUIAll(self):
        self._logger.info("Updating all UI variables")
        self._logger.info(self._settings.get(["selectedResolution"]))
        self.updateUI({"command": "installed", "status": self.installed})
        self.updateUI({"command": "isHubS", "status": self.isHubS})
        self.updateUI({"command": "selectedResolution", "data": self._settings.get(["selectedResolution"])})
        self.updateUI({"command": "frameRate", "data": self._settings.get(["frameRate"])})
        self.updateUI({"command": "quality", "data": self._settings.get(["quality"])})
        self.updateUI({"command": "yuv", "data": self._settings.get(["yuv"])})

    def installPackage(self):
        if self.isHubS and not self.installed:
            self._logger.info('Installing Webcam Package')
            self.updateUI({"command": "installationStart"})
            call(["sudo sh /home/pi/OctoPrint/venv/lib/python2.7/site-packages/octoprint_webcampackage/static/webcam_install.sh"], shell=True)
            self.updateUI({"command": "installationFinished"})
            self.installed = self.checkWebcamFlag()
            self.updateUI({"command": "installed", "status": self.installed})
        else:
            self._logger.info('Webcam already installed')
