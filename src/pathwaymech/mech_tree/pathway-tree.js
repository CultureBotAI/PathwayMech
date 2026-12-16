/* Browse existing pathway classifications by the source of each record's identifier. */
(() => {
  "use strict";
  const root = document.getElementById("pathway-tree");
  let index;
  document.querySelector(".skip-link").addEventListener("click", event => {
    event.preventDefault();
    document.getElementById("main-content").focus();
  });
  MechTree.mount(root, {
    title: "Pathway records", groupsPartitionRecords: true,
    relationshipsNote: "Open the pathway record to see its annotations and links.",
    async groups() {
      const response = await fetch("pathway_index.json");
      if (!response.ok) throw Error("Could not load pathway catalogue");
      const {records} = await response.json();
      index = createPortableTree({records: records.map(row => ({
        id: row.id, label: row.label || row.id, group: row.id.split(":")[0],
        categories: [row.pathway_type || "No recorded pathway type"], url: row.page,
      }))});
      return index.groups();
    },
    records: (...args) => index.records(...args),
    record: id => index.record(id),
  });
})();
