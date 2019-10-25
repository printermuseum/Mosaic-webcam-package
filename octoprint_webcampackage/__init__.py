# coding=utf-8
from __future__ import absolute_import
from distutils.version import LooseVersion

import octoprint.plugin
from . import Webcam


class WebcamPlugin(octoprint.plugin.TemplatePlugin,
                   octoprint.plugin.AssetPlugin,
                   octoprint.plugin.StartupPlugin,
                   octoprint.plugin.SimpleApiPlugin,
                   octoprint.plugin.EventHandlerPlugin,
                   octoprint.plugin.SettingsPlugin
                   ):

    # STARTUPPLUGIN
    def on_after_startup(self):
        self._logger.info("%s Plugin STARTED" % self._plugin_info)
        self.webcam = Webcam.Webcam(self)
        self.webcam.installed = self.webcam.checkWebcamFlag()
        self.webcam.updateUI({"command": "installed", "status": self.webcam.installed})
        self.webcam.updateUI({"command": "isHubS", "status": self.webcam.isHubS})

    # TEMPLATEPLUGIN
    def get_template_configs(self):
        return [
            dict(type="navbar", custom_bindings=False),
            dict(type="settings", custom_bindings=False)
        ]

    # ASSETPLUGIN
    def get_assets(self):
        return dict(
            css=["css/webcampackage.css"],
            js=["js/webcampackage.js"],
            less=["less/webcampackage.less"]
        )

    def get_settings_defaults(self):
        return dict(installed=False)

    # SIMPLEAPIPLUGIN POST, runs first before on_api_commands, responds to commands from palette,js, any strings inside array = mandatory
    def get_api_commands(self):
        return dict(installPackage=[])

    # SIMPLEAPIPLUGIN POST, to handle commands listed in get_api_commands
    def on_api_command(self, command, data):
        if command == "installPackage":
            self.webcam.installPackage()

    def on_event(self, event, payload):
        try:
            if "ClientOpened" in event:
                self.webcam.installed = self.webcam.checkWebcamFlag()
                self.webcam.updateUI({"command": "installed", "status": self.webcam.installed})
                self.webcam.updateUI({"command": "isHubS", "status": self.webcam.isHubS})
        except Exception as e:
            self._logger.info(e)


# If you want your plugin to be registered within OctoPrint under a different name than what you defined in setup.py
# ("OctoPrint-PluginSkeleton"), you may define that here. Same goes for the other metadata derived from setup.py that
# can be overwritten via __plugin_xyz__ control properties. See the documentation for that.


def __plugin_load__():
    global __plugin_implementation__
    __plugin_implementation__ = WebcamPlugin()
