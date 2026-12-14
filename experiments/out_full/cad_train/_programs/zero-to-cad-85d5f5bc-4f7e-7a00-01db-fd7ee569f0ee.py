import sand3d as s3d

HEX_FLAT_TO_FLAT = 18
HEX_DEPTH = 5

hex_prism = s3d.extrude("hex_prism", s3d.polygon(6, HEX_FLAT_TO_FLAT), HEX_DEPTH)