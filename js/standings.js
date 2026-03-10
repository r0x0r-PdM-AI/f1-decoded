const tabDrivers = document.getElementById("tab-drivers");
const tabConstructors = document.getElementById("tab-constructors");
const panelDrivers = document.getElementById("panel-drivers");
const panelConstructors = document.getElementById("panel-constructors");

const activeTabClasses = [
  "border-b-2",
  "border-accent-amber",
  "text-accent-white",
];
const inactiveTabClass = "text-silver-400";

function setActiveTab(activeTab, inactiveTab, activePanel, inactivePanel) {
  if (activeTab.dataset.active === "true") {
    return;
  }

  activePanel.classList.remove("hidden");
  inactivePanel.classList.add("hidden");

  activeTab.classList.add(...activeTabClasses);
  activeTab.classList.remove(inactiveTabClass);
  activeTab.dataset.active = "true";

  inactiveTab.classList.remove(...activeTabClasses);
  inactiveTab.classList.add(inactiveTabClass);
  inactiveTab.dataset.active = "false";
}

if (tabDrivers && tabConstructors && panelDrivers && panelConstructors) {
  tabDrivers.addEventListener("click", () => {
    setActiveTab(tabDrivers, tabConstructors, panelDrivers, panelConstructors);
  });

  tabConstructors.addEventListener("click", () => {
    setActiveTab(tabConstructors, tabDrivers, panelConstructors, panelDrivers);
  });
}
