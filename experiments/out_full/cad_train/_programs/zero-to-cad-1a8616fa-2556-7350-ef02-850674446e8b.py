import sand3d as s3d

ROD_DIAMETER = 10.0
ROD_LENGTH = 80.0
COLLAR_DIAMETER = 16.0
COLLAR_LENGTH = 30.0
Z_STEP = 5.0
END_CHAMFER = 1.0

pre_collar = (ROD_LENGTH - COLLAR_LENGTH) / 2
mid1 = pre_collar + Z_STEP
mid2 = pre_collar + COLLAR_LENGTH - Z_STEP
end_collar = pre_collar + COLLAR_LENGTH
profile = [
    (ROD_DIAMETER / 2, 0),
    (ROD_DIAMETER / 2, pre_collar),
    (COLLAR_DIAMETER / 2, mid1),
    (ROD_DIAMETER / 2, mid2),
    (COLLAR_DIAMETER / 2, end_collar),
    (ROD_DIAMETER / 2, ROD_LENGTH),
    (0, ROD_LENGTH),
    (0, 0),
]
rod = s3d.revolve("TurnedRod", profile)
s3d.chamfer(rod, END_CHAMFER)