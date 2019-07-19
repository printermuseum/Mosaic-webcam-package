function WebcamViewModel(parameters) {
  var self = this;

  self.connected = ko.observable(false);
  self.connectionStatus = ko.computed(function () {
    return self.connected() ? 'Connected' : 'Not Connected'
  });

}

/* ======================
  RUN
  ======================= */

$(function () {
  OCTOPRINT_VIEWMODELS.push({
    // This is the constructor to call for instantiating the plugin
    construct: WebcamViewModel,
    elements: ["#tab_plugin_webcam-package"]
  }); // This is a list of dependencies to inject into the plugin. The order will correspond to the "parameters" arguments above // Finally, this is the list of selectors for all elements we want this view model to be bound to.
});
