import sand3d as s3d
import math
OUTER_DIA = 80.0
THICKNESS = 5.0
LATTICE_PITCH = 12.0
TETRA_EDGE = 6.0
CLIP_HEIGHT = 8.0
CLIP_THICKNESS = 2.0
CLIP_ARM_WIDTH = 14.0
plate = s3d.cylinder("VentedPlate", OUTER_DIA, THICKNESS)
tri_height = TETRA_EDGE * math.sqrt(3) / 2
triangle = s3d.poly([(-TETRA_EDGE / 2, -tri_height / 3), (TETRA_EDGE / 2, -tri_height / 3), (0, 2 * tri_height / 3)])
s3d.pocket(plate, triangle, depth=TETRA_EDGE * math.sqrt(2 / 3), on=s3d.grid(9, 9, LATTICE_PITCH, LATTICE_PITCH).move(z=THICKNESS))
clip_x = OUTER_DIA / 2 - CLIP_THICKNESS / 2
clip = s3d.extrude("ClipBase", s3d.rect(CLIP_THICKNESS, CLIP_ARM_WIDTH), CLIP_HEIGHT, taper=5)
clip = s3d.at(clip, x=clip_x - CLIP_THICKNESS / 4)
slot = s3d.extrude("ClipSlot", s3d.rect(CLIP_THICKNESS / 2, CLIP_ARM_WIDTH / 2), CLIP_HEIGHT / 2)
slot = s3d.at(slot, x=clip_x - CLIP_THICKNESS / 4)
s3d.cut(clip, slot)
s3d.join(plate, clip)