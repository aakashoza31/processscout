import sand3d as s3d

SIDE = 100.0
CUT = 12.0
DEPTH = 10.0

plate = s3d.extrude("corner_notched_plate", s3d.poly([(-SIDE / 2 + CUT, SIDE / 2), (SIDE / 2 - CUT, SIDE / 2), (SIDE / 2 - CUT, SIDE / 2 - CUT), (SIDE / 2, SIDE / 2 - CUT), (SIDE / 2, -SIDE / 2 + CUT), (SIDE / 2 - CUT, -SIDE / 2 + CUT), (SIDE / 2 - CUT, -SIDE / 2), (-SIDE / 2 + CUT, -SIDE / 2), (-SIDE / 2 + CUT, -SIDE / 2 + CUT), (-SIDE / 2, -SIDE / 2 + CUT), (-SIDE / 2, SIDE / 2 - CUT), (-SIDE / 2 + CUT, SIDE / 2 - CUT)]), DEPTH)