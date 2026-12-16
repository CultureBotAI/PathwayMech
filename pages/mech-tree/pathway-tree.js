/* Browse existing pathway classifications by the source of each record's identifier. */
(() => {
  "use strict";
  const root = document.getElementById("pathway-tree");
  const main = document.getElementById("main-content");
  document.querySelector(".skip-link")?.addEventListener("click", event => {
    if (!main) return;
    event.preventDefault();
    main.focus();
  });
  async function readCatalogue() {
    const response = await fetch("pathway_index.json");
    if (!response.ok) throw Error("Could not load pathway catalogue");
    const {records} = await response.json();
    return createPortableTree({records: records.map(row => ({
      id: row.id, label: (row.display_label ?? row.label) || row.id,
      group: /^([^:]+):/.exec(row.id)?.[1] || "Source unassigned",
      categories: [row.pathway_type || "No recorded pathway type"], url: row.page,
    }))});
  }
  let loading;
  function index() {
    loading ??= readCatalogue().catch(error => { loading = undefined; throw error; });
    return loading;
  }
  MechTree.mount(root, {
    title: "Pathway records", groupsPartitionRecords: true,
    relationshipsNote: "Open the pathway record to see its annotations and links.",
    groups: async () => (await index()).groups(),
    records: async (...args) => (await index()).records(...args),
    record: async id => (await index()).record(id),
  });
})();
