---
database-plugin: basic
Type: []
Status:
sticker: ""
---
 ```yaml:dbfolder
name: Projects
description: Projects
columns:
  __file__:
    key: __file__
    id: __file__
    input: markdown
    label: File
    accessorKey: __file__
    isMetadata: true
    skipPersist: false
    isDragDisabled: false
    csvCandidate: true
    position: 1
    isHidden: false
    sortIndex: 1
    width: -36
    isSorted: true
    isSortedDesc: false
    config:
      enable_media_view: true
      link_alias_enabled: true
      media_width: 100
      media_height: 100
      isInline: true
      task_hide_completed: true
      footer_type: none
      persist_changes: false
      content_alignment: text-align-center
      content_vertical_alignment: align-middle
      wrap_content: false
  Group:
    input: select
    accessorKey: Group
    key: Group
    id: Group
    label: Group
    position: 4
    skipPersist: false
    isHidden: false
    sortIndex: -1
    width: 30
    isSorted: false
    isSortedDesc: false
    options:
      - { label: "Mithani", value: "Mithani", color: "hsl(303, 95%, 90%)"}
      - { label: "Medairos", value: "Medairos", color: "hsl(30, 95%, 90%)"}
      - { label: "Djalilian", value: "Djalilian", color: "hsl(203, 95%, 90%)"}
      - { label: "Adams", value: "Adams", color: "hsl(70, 95%, 90%)"}
      - { label: "Wiener", value: "Wiener", color: "hsl(159, 95%, 90%)"}
      - { label: "Morgan", value: "Morgan", color: "hsl(294, 95%, 90%)"}
      - { label: "Yoo", value: "Yoo", color: "hsl(177, 95%, 90%)"}
      - { label: "Weiss", value: "Weiss", color: "hsl(62, 95%, 90%)"}
      - { label: "Tang", value: "Tang", color: "hsl(148, 95%, 90%)"}
      - { label: "Sisk", value: "Sisk", color: "hsl(294, 95%, 90%)"}
      - { label: "Routh", value: "Routh", color: "hsl(185, 95%, 90%)"}
      - { label: "Rocke", value: "Rocke", color: "hsl(211, 95%, 90%)"}
      - { label: "Rezak", value: "Rezak", color: "hsl(211, 95%, 90%)"}
      - { label: "Phillips", value: "Phillips", color: "hsl(9, 95%, 90%)"}
      - { label: "Patel", value: "Patel", color: "hsl(124, 95%, 90%)"}
      - { label: "Li", value: "Li", color: "hsl(106, 95%, 90%)"}
      - { label: "Leis", value: "Leis", color: "hsl(104, 95%, 90%)"}
      - { label: "Klapper", value: "Klapper", color: "hsl(273, 95%, 90%)"}
      - { label: "Formeister", value: "Formeister", color: "hsl(154, 95%, 90%)"}
      - { label: "Hammert", value: "Hammert", color: "hsl(263, 95%, 90%)"}
      - { label: "Formeiester", value: "Formeiester", color: "hsl(199, 95%, 90%)"}
    config:
      enable_media_view: true
      link_alias_enabled: true
      media_width: 100
      media_height: 100
      isInline: false
      task_hide_completed: true
      footer_type: none
      persist_changes: false
      option_source: manual
  Status:
    input: select
    accessorKey: Status
    key: Status
    id: Status
    label: Status
    position: 3
    skipPersist: false
    isHidden: false
    sortIndex: -1
    width: 173
    isSorted: false
    isSortedDesc: false
    options:
      - { label: "Accepted", value: "Accepted", color: "hsl(14, 95%, 90%)"}
      - { label: "Progress", value: "Progress", color: "hsl(148, 95%, 90%)"}
      - { label: "Published", value: "Published", color: "hsl(126, 95%, 90%)"}
      - { label: "Revisions", value: "Revisions", color: "hsl(294, 95%, 90%)"}
      - { label: "Review", value: "Review", color: "hsl(227, 95%, 90%)"}
      - { label: "[,Accepted]", value: "[,Accepted]", color: "hsl(49, 95%, 90%)"}
      - { label: "[,Published]", value: "[,Published]", color: "hsl(340, 95%, 90%)"}
    config:
      enable_media_view: true
      link_alias_enabled: true
      media_width: 100
      media_height: 100
      isInline: false
      task_hide_completed: true
      footer_type: none
      persist_changes: false
      option_source: manual
      content_alignment: text-align-center
      content_vertical_alignment: align-middle
  Type:
    input: select
    accessorKey: Type
    key: Type
    id: Type
    label: Type
    position: 5
    skipPersist: false
    isHidden: false
    sortIndex: -1
    width: 316
    options:
      - { label: "Abstract", value: "Abstract", color: "hsl(111, 95%, 90%)"}
      - { label: "Presentation", value: "Presentation", color: "hsl(279, 95%, 90%)"}
      - { label: "Published Conference", value: "Published Conference", color: "hsl(4, 95%, 90%)"}
      - { label: "Manuscript", value: "Manuscript", color: "hsl(104, 95%, 90%)"}
      - { label: "Chapter", value: "Chapter", color: "hsl(117, 95%, 90%)"}
      - { label: "Publication", value: "Publication", color: "hsl(151, 95%, 90%)"}
      - { label: "[,Abstract]", value: "[,Abstract]", color: "hsl(298, 95%, 90%)"}
      - { label: "[,Presentation]", value: "[,Presentation]", color: "hsl(261, 95%, 90%)"}
    config:
      enable_media_view: true
      link_alias_enabled: true
      media_width: 100
      media_height: 100
      isInline: false
      task_hide_completed: true
      footer_type: none
      persist_changes: false
      option_source: manual
  Title:
    input: text
    accessorKey: Title
    key: Title
    id: Title
    label: Title
    position: 2
    skipPersist: false
    isHidden: false
    sortIndex: -1
    width: 880
    isSorted: false
    isSortedDesc: false
    config:
      enable_media_view: true
      link_alias_enabled: true
      media_width: 100
      media_height: 100
      isInline: true
      task_hide_completed: true
      footer_type: none
      persist_changes: false
      content_alignment: text-align-left
      content_vertical_alignment: align-middle
config:
  remove_field_when_delete_column: false
  cell_size: normal
  sticky_first_column: false
  group_folder_column: 
  remove_empty_folders: false
  automatically_group_files: false
  hoist_files_with_empty_attributes: true
  show_metadata_created: false
  show_metadata_modified: false
  show_metadata_tasks: false
  show_metadata_inlinks: false
  show_metadata_outlinks: false
  show_metadata_tags: false
  source_data: tag
  source_form_result: "#Research/Projects/Products"
  source_destination_path: (3) Research/Notes
  row_templates_folder: /
  current_row_template: 
  pagination_size: 200
  font_size: 16
  enable_js_formulas: false
  formula_folder_path: /
  inline_default: false
  inline_new_position: last_field
  date_format: yyyy-MM-dd
  datetime_format: "yyyy-MM-dd HH:mm:ss"
  metadata_date_format: "yyyy-MM-dd HH:mm:ss"
  enable_footer: false
  implementation: default
filters:
  enabled: true
  conditions:
```
  

