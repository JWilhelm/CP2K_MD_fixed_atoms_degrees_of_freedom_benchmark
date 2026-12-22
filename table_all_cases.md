# Degrees of freedom: all test cases

Reference: from the conserved momenta of an NVE trajectory (count_conserved_momenta.py). start / restart: degrees of freedom printed by CP2K in the run from scratch and in the restarted run.

## Runs with fixed atoms

Wrong with the current CP2K master: 90 of 96. Wrong with this pull request: 0 of 96.

| case | reference | current CP2K master: start | restart | result | this pull request: start | restart | result |
|---|---|---|---|---|---|---|---|
| Ag14_periodic_NONE_fixed_1_atom | 36 | 33 | 33 | count; temperature at restart | 36 | 36 | right |
| Ag14_periodic_NONE_fixed_2_atoms | 35 | 30 | 30 | count; temperature at restart | 35 | 35 | right |
| Ag14_periodic_NONE_fixed_3_atoms_on_a_line | 32 | 27 | 27 | count; temperature at restart | 32 | 32 | right |
| Ag14_periodic_NONE_fixed_3_atoms_not_on_a_line | 33 | 27 | 27 | count; temperature at restart | 33 | 33 | right |
| Ag14_periodic_NONE_fixed_10_atoms | 12 | 6 | 6 | count; temperature at restart | 12 | 12 | right |
| Ag14_periodic_NONE_fixed_13_atoms_one_free | 3 | -3 | - | count; stops: part2 | 3 | 3 | right |
| Ag14_periodic_NONE_fixed_X_of_1_atom | 38 | 35 | 35 | count; temperature at restart | 38 | 38 | right |
| Ag14_periodic_NONE_fixed_Y_of_1_atom | 38 | 35 | 35 | count; temperature at restart | 38 | 38 | right |
| Ag14_periodic_NONE_fixed_Z_of_1_atom | 38 | 35 | 35 | count; temperature at restart | 38 | 38 | right |
| Ag14_periodic_NONE_fixed_XY_of_1_atom | 38 | 34 | 34 | count; temperature at restart | 38 | 38 | right |
| Ag14_periodic_NONE_fixed_XZ_of_1_atom | 38 | 34 | 34 | count; temperature at restart | 38 | 38 | right |
| Ag14_periodic_NONE_fixed_YZ_of_1_atom | 38 | 34 | 34 | count; temperature at restart | 38 | 38 | right |
| Ag14_periodic_NONE_fixed_Z_of_bottom_layer | 34 | 31 | 31 | count; temperature at restart | 34 | 34 | right |
| Ag14_periodic_NONE_fixed_XY_of_bottom_layer | 31 | 26 | 26 | count; temperature at restart | 31 | 31 | right |
| Ag14_periodic_NONE_fixed_XY_of_2_atoms_same_x_and_y | 36 | 32 | 32 | count; temperature at restart | 36 | 36 | right |
| Ag14_periodic_NONE_fixed_XY_of_2_atoms_different_y | 37 | 32 | 32 | count; temperature at restart | 37 | 37 | right |
| Ag14_periodic_NONE_fixed_X_of_1_atom_Y_of_another | 39 | 34 | 34 | count; temperature at restart | 39 | 39 | right |
| Ag14_periodic_NONE_fixed_1_atom_and_Z_of_another | 37 | 32 | 32 | count; temperature at restart | 37 | 37 | right |
| Ag14_periodic_NONE_fixed_1_atom_and_XY_of_another_same_x_and_y | 36 | 31 | 31 | count; temperature at restart | 36 | 36 | right |
| Ag14_periodic_NONE_fixed_Z_of_all_atoms | 25 | 22 | 22 | count | 25 | 25 | right |
| Ag14_periodic_XYZ_fixed_1_atom | 39 | 36 | 36 | count; temperature at restart | 39 | 39 | right |
| Ag14_periodic_XYZ_fixed_2_atoms | 36 | 33 | 33 | count; temperature at restart | 36 | 36 | right |
| Ag14_periodic_XYZ_fixed_3_atoms_on_a_line | 33 | 30 | 30 | count; temperature at restart | 33 | 33 | right |
| Ag14_periodic_XYZ_fixed_3_atoms_not_on_a_line | 33 | 30 | 30 | count; temperature at restart | 33 | 33 | right |
| Ag14_periodic_XYZ_fixed_10_atoms | 12 | 9 | 9 | count; temperature at restart | 12 | 12 | right |
| Ag14_periodic_XYZ_fixed_13_atoms_one_free | 3 | 0 | 0 | count; stops: part2 | 3 | 3 | right |
| Ag14_periodic_XYZ_fixed_X_of_1_atom | 39 | 38 | 38 | count; temperature at restart | 39 | 39 | right |
| Ag14_periodic_XYZ_fixed_Y_of_1_atom | 39 | 38 | 38 | count; temperature at restart | 39 | 39 | right |
| Ag14_periodic_XYZ_fixed_Z_of_1_atom | 39 | 38 | 38 | count; temperature at restart | 39 | 39 | right |
| Ag14_periodic_XYZ_fixed_XY_of_1_atom | 39 | 37 | 37 | count; temperature at restart | 39 | 39 | right |
| Ag14_periodic_XYZ_fixed_XZ_of_1_atom | 39 | 37 | 37 | count; temperature at restart | 39 | 39 | right |
| Ag14_periodic_XYZ_fixed_YZ_of_1_atom | 39 | 37 | 37 | count; temperature at restart | 39 | 39 | right |
| Ag14_periodic_XYZ_fixed_Z_of_bottom_layer | 35 | 34 | 34 | count; temperature at restart | 35 | 35 | right |
| Ag14_periodic_XYZ_fixed_XY_of_bottom_layer | 31 | 29 | 29 | count; temperature at restart | 31 | 31 | right |
| Ag14_periodic_XYZ_fixed_XY_of_2_atoms_same_x_and_y | 37 | 35 | 35 | count; temperature at restart | 37 | 37 | right |
| Ag14_periodic_XYZ_fixed_XY_of_2_atoms_different_y | 37 | 35 | 35 | count; temperature at restart | 37 | 37 | right |
| Ag14_periodic_XYZ_fixed_X_of_1_atom_Y_of_another | 39 | 37 | 37 | count; temperature at restart | 39 | 39 | right |
| Ag14_periodic_XYZ_fixed_1_atom_and_Z_of_another | 38 | 35 | 35 | count; temperature at restart | 38 | 38 | right |
| Ag14_periodic_XYZ_fixed_1_atom_and_XY_of_another_same_x_and_y | 37 | 34 | 34 | count; temperature at restart | 37 | 37 | right |
| Ag14_periodic_XYZ_fixed_Z_of_all_atoms | 26 | 25 | 25 | count | 26 | 26 | right |
| Ag14_periodic_Z_fixed_1_atom | 38 | 34 | 34 | count; temperature at restart | 38 | 38 | right |
| Ag14_periodic_Z_fixed_2_atoms | 36 | 31 | 31 | count; temperature at restart | 36 | 36 | right |
| Ag14_periodic_Z_fixed_10_atoms | 12 | 7 | 7 | count; temperature at restart | 12 | 12 | right |
| Ag14_periodic_Z_fixed_X_of_1_atom | 39 | 36 | 36 | count; temperature at restart | 39 | 39 | right |
| Ag14_periodic_Z_fixed_Z_of_1_atom | 38 | 36 | 36 | count; temperature at restart | 38 | 38 | right |
| Ag14_periodic_Z_fixed_XY_of_1_atom | 38 | 35 | 35 | count; temperature at restart | 38 | 38 | right |
| Ag14_periodic_Z_fixed_Z_of_bottom_layer | 34 | 32 | 32 | count; temperature at restart | 34 | 34 | right |
| Ag14_periodic_Z_fixed_XY_of_2_atoms_same_x_and_y | 36 | 33 | 33 | count; temperature at restart | 36 | 36 | right |
| Ag14_periodic_XY_fixed_1_atom | 39 | 35 | 35 | count; temperature at restart | 39 | 39 | right |
| Ag14_periodic_XY_fixed_2_atoms | 36 | 32 | 32 | count; temperature at restart | 36 | 36 | right |
| Ag14_periodic_XY_fixed_10_atoms | 12 | 8 | 8 | count; temperature at restart | 12 | 12 | right |
| Ag14_periodic_XY_fixed_X_of_1_atom | 39 | 37 | 37 | count; temperature at restart | 39 | 39 | right |
| Ag14_periodic_XY_fixed_Z_of_1_atom | 39 | 37 | 37 | count; temperature at restart | 39 | 39 | right |
| Ag14_periodic_XY_fixed_XY_of_1_atom | 39 | 36 | 36 | count; temperature at restart | 39 | 39 | right |
| Ag14_periodic_XY_fixed_Z_of_bottom_layer | 35 | 33 | 33 | count; temperature at restart | 35 | 35 | right |
| Ag14_periodic_XY_fixed_XY_of_2_atoms_same_x_and_y | 37 | 34 | 34 | count; temperature at restart | 37 | 37 | right |
| Ag2_periodic_NONE_fixed_1_atom | 1 | -2 | - | count; stops: part2 | 1 | 1 | right |
| Ag2_periodic_NONE_fixed_Z_of_1_atom | 2 | 0 | 0 | count; stops: part2 | 2 | 2 | right |
| Ag2_periodic_NONE_fixed_Z_of_2_atoms | 1 | -1 | - | count; stops: part2 | 1 | 1 | right |
| Ag2_periodic_XYZ_fixed_1_atom | 3 | 0 | 0 | count | 3 | 3 | right |
| Ag2_periodic_XYZ_fixed_Z_of_1_atom | 3 | 2 | 2 | count; temperature at restart | 3 | 3 | right |
| Ag2_periodic_XYZ_fixed_Z_of_2_atoms | 2 | 1 | 1 | count | 2 | 2 | right |
| Ag8_chain_periodic_NONE_fixed_6_atoms | 5 | 1 | 0 | count; stops: part2 | 5 | 5 | right |
| Ag8_chain_periodic_NONE_fixed_XY_of_all_atoms | 7 | 3 | 3 | count | 7 | 7 | right |
| Ag8_chain_periodic_Z_fixed_XY_of_all_atoms | 7 | 4 | 4 | count | 7 | 7 | right |
| Ag2_periodic_NONE_fixed_1_atom_and_XY_of_the_other | 1 | -4 | - | count; stops: part2 | 1 | 1 | right |
| water8_periodic_NONE_fixed_O_of_1_molecule | 66 | 63 | 63 | count; temperature at restart | 66 | 66 | right |
| water8_periodic_NONE_fixed_1_molecule | 63 | 57 | 57 | count; temperature at restart | 63 | 63 | right |
| water8_periodic_NONE_fixed_Z_of_all_O | 61 | 58 | 58 | count; temperature at restart | 61 | 61 | right |
| water8_rigid_periodic_NONE_fixed_O_of_1_molecule | 42 | 39 | 39 | count; temperature at restart | 42 | 42 | right |
| water8_periodic_XYZ_fixed_O_of_1_molecule | 69 | 66 | 66 | count; temperature at restart | 69 | 69 | right |
| water8_periodic_XYZ_fixed_1_molecule | 63 | 60 | 60 | count; temperature at restart | 63 | 63 | right |
| water8_periodic_XYZ_fixed_Z_of_all_O | 62 | 61 | 61 | count; temperature at restart | 62 | 62 | right |
| water8_rigid_periodic_XYZ_fixed_O_of_1_molecule | 45 | 42 | 42 | count; temperature at restart | 45 | 45 | right |
| Ag6N2_xTB_periodic_NONE_fixed_1_Ag | 18 | 16 | 15 | count; temperature after 20 steps; temperature at restart | 18 | 18 | right |
| Ag6N2_xTB_periodic_NONE_fixed_2_Ag | 17 | 13 | 12 | count; temperature after 20 steps; temperature at restart | 17 | 17 | right |
| Ag6N2_xTB_periodic_NONE_fixed_6_Ag | 5 | 1 | 0 | count; stops: part2 | 5 | 5 | right |
| Ag6N2_xTB_periodic_NONE_fixed_6_Ag_CONSTRAINT_INIT | 5 | 1 | 0 | count; stops: part2 | 5 | 5 | right |
| Ag16_slab_NOSE_GLOBAL_fixed_2_bottom_layers | 24 | 21 | 21 | count; temperature at restart | 24 | 24 | right |
| water8_NOSE_GLOBAL_fixed_O_of_2_molecules | 66 | 63 | 63 | count; temperature at restart | 66 | 66 | right |
| Ag14_periodic_NONE_NOSE_GLOBAL_fixed_1_atom | 36 | 33 | 33 | count; temperature at restart | 36 | 36 | right |
| Ag16_slab_NOSE_MOLECULE_fixed_2_bottom_layers | 24 | 24 | 24 | temperature at restart | 24 | 24 | right |
| water8_NOSE_MOLECULE_fixed_O_of_2_molecules | 66 | 66 | 66 | temperature at restart | 66 | 66 | right |
| Ag14_periodic_NONE_NOSE_MOLECULE_fixed_1_atom | 39 | 39 | 39 | temperature at restart | 39 | 39 | right |
| Ag16_slab_NOSE_MASSIVE_fixed_2_bottom_layers | 24 | 24 | not allowed | right | 24 | not allowed | right |
| water8_NOSE_MASSIVE_fixed_O_of_2_molecules | 66 | 66 | not allowed | right | 66 | not allowed | right |
| Ag14_periodic_NONE_NOSE_MASSIVE_fixed_1_atom | 39 | 39 | not allowed | right | 39 | not allowed | right |
| Ag16_slab_CSVR_GLOBAL_fixed_2_bottom_layers | 24 | 21 | 21 | count; temperature at restart | 24 | 24 | right |
| water8_CSVR_GLOBAL_fixed_O_of_2_molecules | 66 | 63 | 63 | count; temperature at restart | 66 | 66 | right |
| Ag14_periodic_NONE_CSVR_GLOBAL_fixed_1_atom | 36 | 33 | 33 | count; temperature at restart | 36 | 36 | right |
| Ag16_slab_CSVR_MOLECULE_fixed_2_bottom_layers | 24 | 24 | 24 | temperature at restart | 24 | 24 | right |
| water8_CSVR_MOLECULE_fixed_O_of_2_molecules | 66 | 66 | 66 | temperature at restart | 66 | 66 | right |
| Ag14_periodic_NONE_CSVR_MOLECULE_fixed_1_atom | 39 | 39 | 39 | temperature at restart | 39 | 39 | right |
| Ag16_slab_CSVR_MASSIVE_fixed_2_bottom_layers | 24 | 24 | not allowed | right | 24 | not allowed | right |
| water8_CSVR_MASSIVE_fixed_O_of_2_molecules | 66 | 66 | not allowed | right | 66 | not allowed | right |
| Ag14_periodic_NONE_CSVR_MASSIVE_fixed_1_atom | 39 | 39 | not allowed | right | 39 | not allowed | right |

## Runs that this pull request does not change (nothing fixed, or an atom held by a restraint)

Energy files different between the two builds: 0 of 9.

| case | current CP2K master | this pull request | energy files identical | reference |
|---|---|---|---|---|
| Ag14_periodic_NONE_nothing_fixed | 36 | 36 | yes | 36 |
| Ag14_periodic_XYZ_nothing_fixed | 39 | 39 | yes | 39 |
| Ag14_periodic_Z_nothing_fixed | 37 | 37 | yes | 38 |
| Ag14_periodic_XY_nothing_fixed | 38 | 38 | yes | 39 |
| Ag8_chain_periodic_NONE_nothing_fixed | 19 | 19 | yes | 18 |
| water8_periodic_NONE_nothing_fixed | 66 | 66 | yes | 66 |
| water8_periodic_XYZ_nothing_fixed | 69 | 69 | yes | 69 |
| Ag14_periodic_NONE_restrained_1_atom | 36 | 36 | yes | 39 |
| Ag14_periodic_XYZ_restrained_1_atom | 39 | 39 | yes | 42 |
