# A Software Modelling Framework for IoT-Based System of Systems

Supplementary material for the paper by Muhammad Waqar Aziz, Najeeb Ullah, Moslem Mohammad Nazer Jawich, and Shabbab Ali Algamdi.

## Contents

| Folder | What it holds |
| --- | --- |
| `uml/` | The MUP-4-IoT-SoS UML profile and the design models of Figures 6-9, in Eclipse UML2 format |
| `ontology/` | The OWL ontology of the meta-model, with the original version kept for reference |
| `figures/` | Figures 1, 3 and 6-9 as PNG and SVG, and the script that draws and checks Figures 6-9 |
| `evaluation/` | Service call counts, the metric calculation, the expressiveness ratings, and the model definitions |

## Using the UML files

Keep all files of the `uml/` folder together, because the models refer to the profile in the same folder. Open them in Eclipse Papyrus or another tool that reads Eclipse UML2 files. They hold the model content only. The diagrams are provided in `figures/`.

The profile and the four models pass the validation of the Eclipse UML2 library with no errors or warnings.

## Repeating the calculations

```
python evaluation/compute_metrics.py
```

This prints the coupling, cohesion and reusability factors reported in the paper. To redraw and check Figures 6-9 (requires `cairosvg`):

```
cd figures
python draw_and_check_models.py
```

## Notes

- Response times, WCET values, provider URIs and decision rules are illustrative. They are not measurements or operational policy.
- The InterSCity and SmartCityWare material consists of the service and call counts used for the comparison.
- The original ontology was developed by Usman Ahmed. The current version adds the owner, URI, communication style and protocol, and represents the choreographer, fault handler and analyzer as parts of a service rather than as kinds of service.
