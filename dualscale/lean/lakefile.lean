import Lake
open Lake DSL

package dualscale {
  -- add package configuration options here
}

@[default_target]
lean_lib DualScale {
  -- add library configuration options here
}

require mathlib from git
  "https://github.com/leanprover-community/mathlib4.git" @ "v4.34.0-rc2"
