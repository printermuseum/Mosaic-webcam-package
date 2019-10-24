import os
from subprocess import call


class Webcam():
    def __init__(self, plugin):
        self._logger = plugin._logger
        self._plugin_manager = plugin._plugin_manager
        self._identifier = plugin._identifier
        self.installed = False

    def checkWebcamFlag(self):
        webcam_flag_path = "/home/pi/.mosaicdata/webcam_flag"
        return os.path.isfile(webcam_flag_path)

    def updateUI(self, data):
        self._logger.info("Updating UI: %s" % data["command"])
        self._plugin_manager.send_plugin_message(self._identifier, data)

    def installPackage(self):
        if not self.installed:
            self._logger.info('Installing Webcam Package')
            self.updateUI({"command": "installationStart"})
            call(["sudo sh /home/pi/OctoPrint/venv/lib/python2.7/site-packages/octoprint_webcampackage/static/webcam_install.sh"], shell=True)
            self.updateUI({"command": "installationFinished"})
            self.installed = self.checkWebcamFlag()
            self.updateUI({"command": "installed", "status": self.installed})
        else:
            self._logger.info('Webcam already installed')
