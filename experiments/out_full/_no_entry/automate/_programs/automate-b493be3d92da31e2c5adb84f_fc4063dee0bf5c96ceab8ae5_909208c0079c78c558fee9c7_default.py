import sand3d as s3d


def twin_sprocket():
    fixed_sprocket = fixed_sprocket_body()
    sliding_sprocket = sliding_sprocket_(fixed_sprocket, "sliding_sprocket", x=74.77, y=-0.63, z=86.29, rx=90)
    return s3d.assembly("twin_sprocket", fixed_sprocket, sliding_sprocket)


def sliding_sprocket_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_sprocket = s3d.at(sliding_sprocket_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_sprocket, frame, kind="prismatic", range=(0, 24.1))
    return sliding_sprocket


def fixed_sprocket_body():
    sprocket_1 = s3d.transform(sprocket("sprocket_1"), x=32.95, y=-12.06, z=187.87)
    return s3d.group("fixed_sprocket", sprocket_1)


def sliding_sprocket_body(name):
    piece = s3d.transform(sprocket(f"{name}_piece"), x=-107.66, y=20.7, z=-12.7, rx=-90)
    return s3d.group(name, piece)


def sprocket(name, diameter=218.88, thickness=25.4):
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(plate, 38.17, on=(-109.32, -0.39))
    s3d.hole(plate, 38.35, on=(57.13, 93.03))
    s3d.hole(plate, 39.76, on=(-57.76, 92.49))
    s3d.hole(plate, 40.36, on=(-97.97, -48.92))
    s3d.hole(plate, 40.52, on=(98.21, 48.14))
    s3d.hole(plate, 40.73, on=(98.21, -48.92))
    s3d.hole(plate, 40.79, on=(109.56, -0.39))
    s3d.hole(plate, 41.12, on=(-97.97, 48.14))
    s3d.hole(plate, 42.1, on=(0.12, 109.05))
    s3d.hole(plate, 42.75, on=(-60.88, -91.26))
    s3d.hole(plate, 43.21, on=(60.88, -91.41))
    s3d.hole(plate, 49.55, on=(0.12, -109.83))
    return s3d.at(plate, rx=90)
