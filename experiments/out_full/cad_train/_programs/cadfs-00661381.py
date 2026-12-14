import sand3d as s3d

LENGTH = 84.45
WIDTH = 34.49
THICKNESS = 4
END_D = WIDTH + 0.1
MID_D = 29
CENTER_HOLE_D = 20
END_OFFSET = (LENGTH - END_D) / 2
RECESS_D = 12
RECESS_DEPTH = 2
NOTCH_X = 18
NOTCH_Y = 14

end_left = s3d.at(s3d.cylinder("left lobe", END_D, THICKNESS), x=-END_OFFSET)
end_right = s3d.at(s3d.cylinder("right lobe", END_D, THICKNESS), x=END_OFFSET)
web = s3d.cylinder("central boss", MID_D, THICKNESS)
plate = s3d.join(end_left, end_right, web)
s3d.hole(plate, CENTER_HOLE_D)
notch_frames = [s3d.Frame((-NOTCH_X, NOTCH_Y, THICKNESS)), s3d.Frame((NOTCH_X, -NOTCH_Y, THICKNESS))]
s3d.pocket(plate, s3d.circle(RECESS_D), depth=RECESS_DEPTH, on=notch_frames)