```mermaid
graph LR
  fire_completion["fire.completion"]
  fire_console_console_attr["fire.console.console_attr"]
  fire_console_console_attr_os["fire.console.console_attr_os"]
  fire_console_console_io["fire.console.console_io"]
  fire_console_console_pager["fire.console.console_pager"]
  fire_console_encoding["fire.console.encoding"]
  fire_console_files["fire.console.files"]
  fire_console_text["fire.console.text"]
  fire_core["fire.core"]
  fire_custom_descriptions["fire.custom_descriptions"]
  fire_decorators["fire.decorators"]
  fire_docstrings["fire.docstrings"]
  fire_formatting["fire.formatting"]
  fire_helptext["fire.helptext"]
  fire_inspectutils["fire.inspectutils"]
  fire_interact["fire.interact"]
  fire_parser["fire.parser"]
  fire_trace["fire.trace"]
  fire_value_types["fire.value_types"]
  fire_completion -->|"2/3"| fire_inspectutils
  fire_console_console_attr -->|"0/2"| fire_console_console_attr_os
  fire_console_console_attr -->|"0/2"| fire_console_encoding
  fire_console_console_attr -->|"0/2"| fire_console_text
  fire_console_console_attr_os -->|"0/4"| fire_console_encoding
  fire_console_console_io -->|"0/1"| fire_console_console_attr
  fire_console_console_io -->|"0/1"| fire_console_console_pager
  fire_console_console_io -->|"0/4"| fire_console_encoding
  fire_console_console_io -->|"0/1"| fire_console_files
  fire_console_console_pager -->|"0/1"| fire_console_console_attr
  fire_console_files -->|"0/1"| fire_console_encoding
  fire_core -->|"3/3"| fire_completion
  fire_core -->|"1/1"| fire_console_console_io
  fire_core -->|"1/1"| fire_decorators
  fire_core -->|"1/1"| fire_formatting
  fire_core -->|"4/5"| fire_helptext
  fire_core -->|"8/8"| fire_inspectutils
  fire_core -->|"0/1"| fire_interact
  fire_core -->|"2/2"| fire_parser
  fire_core -->|"1/1"| fire_trace
  fire_core -->|"2/2"| fire_value_types
  fire_custom_descriptions -->|"4/4"| fire_formatting
  fire_helptext -->|"1/1"| fire_completion
  fire_helptext -->|"8/8"| fire_custom_descriptions
  fire_helptext -->|"2/2"| fire_decorators
  fire_helptext -->|"16/17"| fire_formatting
  fire_helptext -->|"5/5"| fire_inspectutils
  fire_helptext -->|"3/3"| fire_value_types
  fire_inspectutils -->|"1/1"| fire_docstrings
  fire_trace -->|"1/1"| fire_inspectutils
  fire_value_types -->|"1/1"| fire_inspectutils
  linkStyle 0 stroke:#f9a825,stroke-width:4px
  linkStyle 1 stroke:#c62828,stroke-width:3px
  linkStyle 2 stroke:#c62828,stroke-width:3px
  linkStyle 3 stroke:#c62828,stroke-width:3px
  linkStyle 4 stroke:#c62828,stroke-width:5px
  linkStyle 5 stroke:#c62828,stroke-width:2px
  linkStyle 6 stroke:#c62828,stroke-width:2px
  linkStyle 7 stroke:#c62828,stroke-width:5px
  linkStyle 8 stroke:#c62828,stroke-width:2px
  linkStyle 9 stroke:#c62828,stroke-width:2px
  linkStyle 10 stroke:#c62828,stroke-width:2px
  linkStyle 11 stroke:#2e7d32,stroke-width:4px
  linkStyle 12 stroke:#2e7d32,stroke-width:2px
  linkStyle 13 stroke:#2e7d32,stroke-width:2px
  linkStyle 14 stroke:#2e7d32,stroke-width:2px
  linkStyle 15 stroke:#f9a825,stroke-width:6px
  linkStyle 16 stroke:#2e7d32,stroke-width:6px
  linkStyle 17 stroke:#c62828,stroke-width:2px
  linkStyle 18 stroke:#2e7d32,stroke-width:3px
  linkStyle 19 stroke:#2e7d32,stroke-width:2px
  linkStyle 20 stroke:#2e7d32,stroke-width:3px
  linkStyle 21 stroke:#2e7d32,stroke-width:5px
  linkStyle 22 stroke:#2e7d32,stroke-width:2px
  linkStyle 23 stroke:#2e7d32,stroke-width:6px
  linkStyle 24 stroke:#2e7d32,stroke-width:3px
  linkStyle 25 stroke:#f9a825,stroke-width:6px
  linkStyle 26 stroke:#2e7d32,stroke-width:6px
  linkStyle 27 stroke:#2e7d32,stroke-width:4px
  linkStyle 28 stroke:#2e7d32,stroke-width:2px
  linkStyle 29 stroke:#2e7d32,stroke-width:2px
  linkStyle 30 stroke:#2e7d32,stroke-width:2px
```
