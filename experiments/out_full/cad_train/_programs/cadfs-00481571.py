import sand3d as s3d

WIDTH = 32336.6
HEIGHT = 182.88
DEPTH = 1905
PROFILE = [(-15618.3, 0), (15698.3, 0), (15698.3, 81.28), (-15261.3, 81.28), (-15362.4, 182.88), (-16411.5, 182.88), (-16411.5, 81.28), (-15375.1, 81.28)]

part = s3d.extrude("ExtrudedProfile", s3d.poly(PROFILE), DEPTH)