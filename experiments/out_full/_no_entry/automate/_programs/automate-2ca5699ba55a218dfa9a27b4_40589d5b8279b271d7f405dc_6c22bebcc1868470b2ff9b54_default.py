import sand3d as s3d


def rotating_wedge_pair():
    fixed_wedge = fixed_wedge_body()
    turning_wedge = spinning_wedge(fixed_wedge, "turning_wedge", x=-0.01, y=0.04, z=22.51, rx=-30)
    return s3d.assembly("rotating_wedge_pair", fixed_wedge, turning_wedge)


def spinning_wedge(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    turning_wedge = s3d.at(turning_wedge_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", turning_wedge, frame, kind="continuous")
    return turning_wedge


def fixed_wedge_body():
    wedge_1 = s3d.transform(wedge("wedge_1"), x=-0.01, y=0.04, z=22.51)
    return s3d.group("fixed_wedge", wedge_1)


def turning_wedge_body(name):
    turning_wedge_piece = s3d.transform(wedge(f"{name}_piece"), rx=-150)
    return s3d.group(name, turning_wedge_piece)


def wedge(name, w=75, d=77.94, h=45):
    profile = s3d.poly([(-d / 2, h / 2), (d / 2, h / 2), (d / 2, -h / 2)])
    part = s3d.extrude(name, profile, w, both=True, on=s3d.Frame(normal=(1, 0, 0)))
    return part
