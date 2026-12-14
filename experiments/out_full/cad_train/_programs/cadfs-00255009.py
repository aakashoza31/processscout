import sand3d as s3d

CUBE_SIDE = 100.0
CYLINDER_DIAMETER = 70.0
TOP_CYLINDER_DEPTH = 70.0
SIDE_CYLINDER_DEPTH = 70.0

solid = s3d.box("CombinedSolid", CUBE_SIDE, CUBE_SIDE, CUBE_SIDE)
s3d.at(solid, x=17.5, y=35.0, z=35.0)
top_cylinder = s3d.cylinder("TopCylinder", CYLINDER_DIAMETER, TOP_CYLINDER_DEPTH)
s3d.at(top_cylinder, x=-32.5, y=-15.0, z=135.0)
side_cylinder = s3d.cylinder("SideCylinder", CYLINDER_DIAMETER, SIDE_CYLINDER_DEPTH)
s3d.at(side_cylinder, x=-32.5, y=-15.0, z=35.0, rx=90)
s3d.join(solid, top_cylinder, side_cylinder)