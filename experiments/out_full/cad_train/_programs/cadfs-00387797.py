import sand3d as s3d

CAP_RADIUS = 63.5
CAP_CENTER_OFFSET = 127
EXTRUSION_DEPTH = 6.35

plate = s3d.extrude("StadiumPlate", s3d.poly([(-CAP_RADIUS, -CAP_CENTER_OFFSET), s3d.arc(center=(0, -CAP_CENTER_OFFSET), r=CAP_RADIUS, start=180, end=360), (CAP_RADIUS, CAP_CENTER_OFFSET), s3d.arc(center=(0, CAP_CENTER_OFFSET), r=CAP_RADIUS, start=0, end=180)]), EXTRUSION_DEPTH)