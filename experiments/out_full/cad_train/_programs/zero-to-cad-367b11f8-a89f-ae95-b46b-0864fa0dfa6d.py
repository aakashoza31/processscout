import sand3d as s3d

LENGTH = 80
WIDTH = 30
BASE = 3.5
RIB_HEIGHT = 2
RIB_WIDTH = 4
RIB_LENGTH = 22

plate = s3d.extrude("plate", s3d.rect(LENGTH, WIDTH), BASE)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH, r=0.8), RIB_HEIGHT), on=s3d.grid(6, 1, 10).move(y=0), z=BASE)
s3d.join(plate, ribs)
slot = s3d.at(s3d.extrude("edge_slot", s3d.rect(16, 3.5), BASE), x=33)
s3d.cut(plate, slot)
s3d.hole(plate, 15, on=(-27, 0))
s3d.hole(plate, 2.8, on=(29, 4))