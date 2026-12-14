import sand3d as s3d

SECTION_WIDTH = 65.07
SECTION_HEIGHT = 11.34
EXTRUSION_DEPTH = 127.0
BEVEL_WIDTH = 0.0635

slab = s3d.extrude("Profiled slab", s3d.rect(SECTION_WIDTH, SECTION_HEIGHT), EXTRUSION_DEPTH)
slab = s3d.at(slab, x=0, y=0, z=0)
slab = s3d.chamfer(slab, BEVEL_WIDTH, edges="all")