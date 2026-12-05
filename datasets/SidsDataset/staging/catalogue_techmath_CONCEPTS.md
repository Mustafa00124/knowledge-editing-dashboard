## Technology

Operating systems and games consoles. Every pair has a distinguishing parent, so an inheritance question flips; the
file-system universal is asked through the unnamed root, the first-party universal through the unnamed publisher.

| Class | Inclusion | Existential | Universal | Disjoint sibling | Usage | Example member |
| --- | --- | --- | --- | --- | --- | --- |
| `UnixLikeOS` | ⊑ `UnixDescendant` ⊑ `OperatingSystem` | ⊑ ∃`uses_path_separator`.{forward slash}; ⊑ ∃`uses_line_ending`.{LF} | ⊑ ∀`has_filesystem_root`.{a single root directory} | `WindowsOS` | CA, TBox | macOS |
| `WindowsOS` | ⊑ `MicrosoftDOSLineage` ⊑ `OperatingSystem` | ⊑ ∃`uses_path_separator`.{backslash}; ⊑ ∃`uses_line_ending`.{CRLF} | ⊑ ∀`has_filesystem_root`.{drive letters} | `UnixLikeOS` | CA, TBox | Windows XP |
| `UnixDescendant` | ⊑ `OperatingSystem` | ⊑ ∃`default_shell`.{a Unix shell} |  | `MicrosoftDOSLineage` | Parent | (a system descended from Unix) |
| `MicrosoftDOSLineage` | ⊑ `OperatingSystem` | ⊑ ∃`default_shell`.{Command Prompt and PowerShell} |  | `UnixDescendant` | Parent | (a system descended from Microsoft's DOS line) |
| `NintendoConsole` | ⊑ `JapaneseMadeConsole` ⊑ `GamesConsole` | ⊑ ∃`maker_headquartered_in`.{Kyoto}; ⊑ ∃`maker_mascot`.{Mario} | ⊑ ∀`first_party_games_published_by`.{Nintendo} | `MicrosoftConsole` | CA, TBox | the Nintendo 64 |
| `MicrosoftConsole` | ⊑ `AmericanMadeConsole` ⊑ `GamesConsole` | ⊑ ∃`maker_headquartered_in`.{Redmond}; ⊑ ∃`maker_mascot`.{Master Chief} | ⊑ ∀`first_party_games_published_by`.{Microsoft} | `NintendoConsole` | CA, TBox | the Xbox Series X |
| `JapaneseMadeConsole` | ⊑ `GamesConsole` | ⊑ ∃`first_released_in`.{Japan} |  | `AmericanMadeConsole` | Parent | (a console made by a Japanese company) |
| `AmericanMadeConsole` | ⊑ `GamesConsole` | ⊑ ∃`first_released_in`.{North America} |  | `JapaneseMadeConsole` | Parent | (a console made by an American company) |

Excluded members: the Wii and the Switch in "first released" questions (the Wii launched in North America first, the
Switch worldwide); macOS is asked about the path separator and line ending, never about case sensitivity. Windows
accepts forward slashes in many places, so questions ask the convention (the separator of the standard path).

## Mathematics

Shapes with a mathematical form, never bare numbers (inventory). Every pair has a distinguishing parent; the angle and
face-shape universals are asked through the unnamed corner or face. Numeric values are nominals written as words.

| Class | Inclusion | Existential | Universal | Disjoint sibling | Usage | Example member |
| --- | --- | --- | --- | --- | --- | --- |
| `RegularOctagon` | ⊑ `RegularPolygonWithParallelSides` ⊑ `RegularPolygon` | ⊑ ∃`has_angle_sum`.{one thousand eighty degrees}; ⊑ ∃`has_diagonal_count`.{twenty} | ⊑ ∀`has_interior_angle`.{one hundred thirty-five degrees} | `RegularPentagon` | CA, TBox | the stop sign |
| `RegularPentagon` | ⊑ `RegularPolygonWithoutParallelSides` ⊑ `RegularPolygon` | ⊑ ∃`has_angle_sum`.{five hundred forty degrees}; ⊑ ∃`has_diagonal_count`.{five} | ⊑ ∀`has_interior_angle`.{one hundred eight degrees} | `RegularOctagon` | CA, TBox | the Pentagon building |
| `RegularPolygonWithParallelSides` | ⊑ `RegularPolygon` | ⊑ ∃`half_turn_view`.{looks the same after a half turn} |  | `RegularPolygonWithoutParallelSides` | Parent | (a regular polygon with pairs of parallel sides) |
| `RegularPolygonWithoutParallelSides` | ⊑ `RegularPolygon` | ⊑ ∃`half_turn_view`.{looks different after a half turn} |  | `RegularPolygonWithParallelSides` | Parent | (a regular polygon with no two sides parallel) |
| `Cube` | ⊑ `Prism` ⊑ `Polyhedron` | ⊑ ∃`has_vertex_count`.{eight}; ⊑ ∃`has_edge_count`.{twelve} | ⊑ ∀`has_face_shape`.{square} | `RegularTetrahedron` | CA, TBox | a standard die |
| `RegularTetrahedron` | ⊑ `Pyramid` ⊑ `Polyhedron` | ⊑ ∃`has_vertex_count`.{four}; ⊑ ∃`has_edge_count`.{six} | ⊑ ∀`has_face_shape`.{equilateral triangle} | `Cube` | CA, TBox | a D4 die |
| `Prism` | ⊑ `Polyhedron` | ⊑ ∃`has_end_faces`.{two identical parallel end faces} |  | `Pyramid` | Parent | (a solid with two parallel end faces) |
| `Pyramid` | ⊑ `Polyhedron` | ⊑ ∃`has_apex`.{a single apex} |  | `Prism` | Parent | (a solid that rises to an apex) |
| `Triangle` | ⊑ `Polygon` | ⊑ ∃`has_angle_sum`.{one hundred eighty degrees}; ⊑ ∃`has_diagonal_count`.{none} |  | `Quadrilateral` | TBox | the yield sign |
| `Quadrilateral` | ⊑ `Polygon` | ⊑ ∃`has_angle_sum`.{three hundred sixty degrees}; ⊑ ∃`has_diagonal_count`.{two} |  | `Triangle` | TBox | a chessboard |
| `RegularHexagon` | ⊑ `RegularPolygonWithParallelSides` ⊑ `RegularPolygon` |  | ⊑ ∀`has_interior_angle`.{one hundred twenty degrees} | `RegularPentagon` | TBox | a honeycomb cell |

Cautions: the stop sign is the standard (regular) octagon; the regular tetrahedron is a triangular pyramid and the cube a
square prism; the face shape of a cube is close to its definition, so it is asked only through the universal and the
face's corner count. The stored angle-sum and diagonal-count values are the only numbers an axiom states: no record
edits a relation between bare numbers (`divides`, `square_of`, `coprime_with` were dropped, `inventory/mathematics.md`).
