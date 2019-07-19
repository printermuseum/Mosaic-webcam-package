from subprocess import call
import time


class Webcam():
    def __init__(self, plugin):
        self._logger = plugin._logger
        self._plugin_manager = plugin._plugin_manager
        self._identifier = plugin._identifier
        self.installed = False
        self.status = ''

    def updateUI(self, data):
        self._logger.info("Updating UI: %s" % data["command"])
        self._plugin_manager.send_plugin_message(self._identifier, data)

    def installPackage(self):
        self._logger.info('Installing Webcam Package')
        self.updateUI({"command": "installationStart"})
        # call(["sudo sh /home/pi/OctoPrint/venv/lib/python2.7/site-packages/octoprint_webcampackage/misc/webcam_install.sh"], shell=True)
        time.sleep(5)
        self.updateUI({"command": "installationFinished"})
