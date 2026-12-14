import sand3d as s3d
LENGTH = 17678.4
WIDTH = 15240.0
THICKNESS = 1219.2
CHAMFER_RUN = 1270.0
CHAMFER_DROP = 76.2
plate = s3d.extrude("ParametricPlate", s3d.poly([(-LENGTH/2, -WIDTH/2), (LENGTH/2, -WIDTH/2), (LENGTH/2, WIDTH/2), (-LENGTH/2, WIDTH/2)]), THICKNESS - CHAMFER_DROP)
top = s3d.extrude("upper_chamfer", s3d.poly([(-LENGTH/2, -WIDTH/2), (LENGTH/2, -WIDTH/2), (LENGTH/2, WIDTH/2), (-LENGTH/2, WIDTH/2)]), CHAMFER_DROP, on=plate.face("top"))
s3d.delete(top)
