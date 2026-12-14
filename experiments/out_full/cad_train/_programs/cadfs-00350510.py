import sand3d as s3d
import math
BASE_HALF_WIDTH = 103.79
BASE_HALF_DEPTH = 63.31
TOP_HALF_WIDTH = 61.73
TOP_HALF_DEPTH = 37.92
LOFT_HEIGHT = 86.36
ARCH_HALF_WIDTH = 48.88
ARCH_SPRING_HEIGHT = 20.88
ARCH_CROWN_HEIGHT = 69.76
ARCH_DEPTH = 120.904
BLADE_DEPTH = 17.272
SCALE = 0.001
base = s3d.at(s3d.rect(2*BASE_HALF_WIDTH*SCALE,2*BASE_HALF_DEPTH*SCALE),z=0)
top = s3d.at(s3d.rect(2*TOP_HALF_WIDTH*SCALE,2*TOP_HALF_DEPTH*SCALE),z=LOFT_HEIGHT*SCALE)
body = s3d.loft("Loft",base,top)
center_z = (ARCH_CROWN_HEIGHT**2-ARCH_SPRING_HEIGHT**2-ARCH_HALF_WIDTH**2)/(2*(ARCH_CROWN_HEIGHT-ARCH_SPRING_HEIGHT))
radius = ARCH_CROWN_HEIGHT-center_z
arch_profile = s3d.poly([(-ARCH_HALF_WIDTH*SCALE,0),(ARCH_HALF_WIDTH*SCALE,0),(ARCH_HALF_WIDTH*SCALE,ARCH_SPRING_HEIGHT*SCALE),s3d.arc(center=(0,center_z*SCALE),r=radius*SCALE,start=0,end=180),(-ARCH_HALF_WIDTH*SCALE,ARCH_SPRING_HEIGHT*SCALE)])
arch = s3d.extrude("Arch",arch_profile,ARCH_DEPTH*SCALE)
arch = s3d.transform(arch,y=ARCH_DEPTH*SCALE/2,rx=90)
# Measured XZ outline of the source's straight-sided blade profile, in millimetres.
BLADE_OUTLINE = [(-26.02,84.85),(22.33,186.08),(74.21,186.08),(28.37,81.32),(-29.04,81.32)]
blade = s3d.extrude("Blade",s3d.poly([(x*SCALE,z*SCALE) for x,z in BLADE_OUTLINE]),BLADE_DEPTH*SCALE)
blade = s3d.transform(blade,y=BLADE_DEPTH*SCALE/2,rx=90)
s3d.join(body,arch,blade)