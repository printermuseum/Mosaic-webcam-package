function WebcamViewModel(parameters) {
  var self = this;

  self.connected = ko.observable();
  self.connectionStatus = ko.computed(function () {
    return self.connected() ? 'Installed' : 'Not Installed'
  });

  self.installPackage = () => {
    const payload = { command: "installPackage" };
    self.ajaxRequest(payload);
  };

  self.ajaxRequest = payload => {
    return $.ajax({
      url: API_BASEURL + "plugin/webcampackage",
      type: "POST",
      dataType: "json",
      data: JSON.stringify(payload),
      contentType: "application/json; charset=UTF-8"
    });
  };

  self.onBeforeBinding = () => {
    self.connected(false);
  };

}

/* ======================
  RUN
  ======================= */

$(function () {
  OCTOPRINT_VIEWMODELS.push({
    // This is the constructor to call for instantiating the plugin
    construct: WebcamViewModel,
    elements: ["#tab_plugin_webcampackage"]
  }); // This is a list of dependencies to inject into the plugin. The order will correspond to the "parameters" arguments above // Finally, this is the list of selectors for all elements we want this view model to be bound to.
});
