class Webcam():
  def __init__(self, plugin):
    self._logger = plugin._logger
    self._plugin_manager = plugin._plugin_manager
    self._identifier = plugin._identifier
    self._settings = plugin._settings
    self._plugin_version = plugin._plugin_version

  def installPackage(self):
        self._logger.info('Installing Webcam Package')