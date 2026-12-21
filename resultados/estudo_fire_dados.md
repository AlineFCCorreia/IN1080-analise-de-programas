```mermaid
graph LR
  fire_completion["fire.completion"]
  fire_console_console_attr["fire.console.console_attr"]
  fire_console_console_attr_os["fire.console.console_attr_os"]
  fire_console_console_io["fire.console.console_io"]
  fire_console_encoding["fire.console.encoding"]
  fire_console_files["fire.console.files"]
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
  fire_completion -.->|"R20"| fire_core
  fire_completion -.->|"R1"| fire_helptext
  fire_completion -.->|"P3"| fire_inspectutils
  fire_console_console_attr -.->|"R1"| fire_console_console_io
  fire_console_console_attr -.->|"P2"| fire_console_encoding
  fire_console_console_attr_os -.->|"P4"| fire_console_encoding
  fire_console_console_io -.->|"P10"| fire_console_encoding
  fire_console_console_io -.->|"P1"| fire_console_files
  fire_console_encoding -.->|"R16"| fire_console_console_attr
  fire_console_encoding -.->|"R24"| fire_console_console_attr_os
  fire_console_encoding -.->|"R4"| fire_console_console_io
  fire_console_encoding -.->|"R2"| fire_console_files
  fire_console_files -.->|"R1"| fire_console_console_io
  fire_console_files -.->|"P2"| fire_console_encoding
  fire_core -.->|"P8"| fire_completion
  fire_core -.->|"P2"| fire_console_console_io
  fire_core -.->|"P1"| fire_decorators
  fire_core -.->|"P1"| fire_formatting
  fire_core -.->|"P5"| fire_helptext
  fire_core -.->|"P8"| fire_inspectutils
  fire_core -.->|"P1"| fire_interact
  fire_core -.->|"P1"| fire_parser
  fire_core -.->|"P2"| fire_value_types
  fire_custom_descriptions -.->|"P8"| fire_formatting
  fire_custom_descriptions -.->|"R16"| fire_helptext
  fire_decorators -.->|"G 2/2"| fire_core
  fire_decorators -.->|"R3"| fire_core
  fire_decorators -.->|"G 0/3"| fire_helptext
  fire_decorators -.->|"R6"| fire_helptext
  fire_formatting -.->|"R1"| fire_core
  fire_formatting -.->|"G 2/2"| fire_custom_descriptions
  fire_formatting -.->|"R6"| fire_custom_descriptions
  fire_formatting -.->|"R20"| fire_helptext
  fire_helptext -.->|"P1"| fire_completion
  fire_helptext -.->|"R5"| fire_core
  fire_helptext -.->|"P16"| fire_custom_descriptions
  fire_helptext -.->|"P2"| fire_decorators
  fire_helptext -.->|"P23"| fire_formatting
  fire_helptext -.->|"P5"| fire_inspectutils
  fire_helptext -.->|"P3"| fire_value_types
  fire_inspectutils -.->|"R8"| fire_completion
  fire_inspectutils -.->|"R16"| fire_core
  fire_inspectutils -.->|"P1"| fire_docstrings
  fire_inspectutils -.->|"R11"| fire_helptext
  fire_inspectutils -.->|"R4"| fire_trace
  fire_inspectutils -.->|"R2"| fire_value_types
  fire_parser -.->|"R1"| fire_core
  fire_trace -.->|"G 2/3"| fire_core
  fire_trace -.->|"P1"| fire_inspectutils
  fire_value_types -.->|"G 1/1"| fire_core
  fire_value_types -.->|"R4"| fire_core
  fire_value_types -.->|"R3"| fire_helptext
  fire_value_types -.->|"P1"| fire_inspectutils
  linkStyle 0 stroke:#757575,stroke-width:6px
  linkStyle 1 stroke:#757575,stroke-width:2px
  linkStyle 2 stroke:#757575,stroke-width:4px
  linkStyle 3 stroke:#757575,stroke-width:2px
  linkStyle 4 stroke:#757575,stroke-width:3px
  linkStyle 5 stroke:#757575,stroke-width:5px
  linkStyle 6 stroke:#757575,stroke-width:6px
  linkStyle 7 stroke:#757575,stroke-width:2px
  linkStyle 8 stroke:#757575,stroke-width:6px
  linkStyle 9 stroke:#757575,stroke-width:6px
  linkStyle 10 stroke:#757575,stroke-width:5px
  linkStyle 11 stroke:#757575,stroke-width:3px
  linkStyle 12 stroke:#757575,stroke-width:2px
  linkStyle 13 stroke:#757575,stroke-width:3px
  linkStyle 14 stroke:#757575,stroke-width:6px
  linkStyle 15 stroke:#757575,stroke-width:3px
  linkStyle 16 stroke:#757575,stroke-width:2px
  linkStyle 17 stroke:#757575,stroke-width:2px
  linkStyle 18 stroke:#757575,stroke-width:6px
  linkStyle 19 stroke:#757575,stroke-width:6px
  linkStyle 20 stroke:#757575,stroke-width:2px
  linkStyle 21 stroke:#757575,stroke-width:2px
  linkStyle 22 stroke:#757575,stroke-width:3px
  linkStyle 23 stroke:#757575,stroke-width:6px
  linkStyle 24 stroke:#757575,stroke-width:6px
  linkStyle 25 stroke:#2e7d32,stroke-width:3px
  linkStyle 26 stroke:#757575,stroke-width:4px
  linkStyle 27 stroke:#c62828,stroke-width:4px
  linkStyle 28 stroke:#757575,stroke-width:6px
  linkStyle 29 stroke:#757575,stroke-width:2px
  linkStyle 30 stroke:#2e7d32,stroke-width:3px
  linkStyle 31 stroke:#757575,stroke-width:6px
  linkStyle 32 stroke:#757575,stroke-width:6px
  linkStyle 33 stroke:#757575,stroke-width:2px
  linkStyle 34 stroke:#757575,stroke-width:6px
  linkStyle 35 stroke:#757575,stroke-width:6px
  linkStyle 36 stroke:#757575,stroke-width:3px
  linkStyle 37 stroke:#757575,stroke-width:6px
  linkStyle 38 stroke:#757575,stroke-width:6px
  linkStyle 39 stroke:#757575,stroke-width:4px
  linkStyle 40 stroke:#757575,stroke-width:6px
  linkStyle 41 stroke:#757575,stroke-width:6px
  linkStyle 42 stroke:#757575,stroke-width:2px
  linkStyle 43 stroke:#757575,stroke-width:6px
  linkStyle 44 stroke:#757575,stroke-width:5px
  linkStyle 45 stroke:#757575,stroke-width:3px
  linkStyle 46 stroke:#757575,stroke-width:2px
  linkStyle 47 stroke:#f9a825,stroke-width:4px
  linkStyle 48 stroke:#757575,stroke-width:2px
  linkStyle 49 stroke:#2e7d32,stroke-width:2px
  linkStyle 50 stroke:#757575,stroke-width:5px
  linkStyle 51 stroke:#757575,stroke-width:4px
  linkStyle 52 stroke:#757575,stroke-width:2px
```
