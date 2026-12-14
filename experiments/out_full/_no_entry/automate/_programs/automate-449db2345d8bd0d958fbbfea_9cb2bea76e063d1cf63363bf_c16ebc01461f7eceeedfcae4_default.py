import sand3d as s3d


def spool():
    central_hub = central_hub_body()
    left_flange = spool_flange(central_hub, "left_flange", y=-69.8, z=54, rx=-90)
    right_flange = spool_flange(central_hub, "right_flange", y=69.9, z=54, rx=90)
    return s3d.assembly("spool", central_hub, left_flange, right_flange)


def spool_flange(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    flange = s3d.at(flange_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", flange, frame, kind="continuous")
    return flange


def central_hub_body():
    spool_barrel_piece = s3d.transform(spool_barrel("central_hub_piece"), x=0, y=0.05, z=54, rx=0, ry=0, rz=0)
    return s3d.group("central_hub", spool_barrel_piece)


def flange_body(name):
    flange_piece = s3d.transform(
        tube(f"{name}_piece", d=107.95, length=6.35, bore=70.36), x=0, y=0, z=3.17, rx=90, ry=0, rz=0
    )
    return s3d.group(name, flange_piece)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, rx=90)


def spool_barrel(name):
    return tube(name, d=69.85, length=139.7, bore=27.94)
