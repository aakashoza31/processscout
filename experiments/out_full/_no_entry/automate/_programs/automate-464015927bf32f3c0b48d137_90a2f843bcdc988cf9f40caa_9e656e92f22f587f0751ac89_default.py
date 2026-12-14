import math
import sand3d as s3d


def lead_screw_mechanism():
    box = box_body()
    rod_body = lead_screw(box, "rod_body", x=-0.4, y=-65, z=21.2, rx=-90)
    return s3d.assembly("lead_screw_mechanism", box, rod_body)


def lead_screw(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rod_body = s3d.at(rod_body_fn(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", rod_body, frame, kind="prismatic", range=(-13, 13))
    s3d.joint(f"{name}_spin", rod_body, frame, kind="continuous")
    return rod_body


def box_body():
    box_piece = s3d.transform(box("box_body_piece"), x=-0.04, y=52.3, z=22.47)
    return s3d.group("box_body", box_piece)


def rod_body_fn(name):
    rod_piece = s3d.transform(rod(f"{name}_piece"), z=65, rx=90)
    return s3d.group(name, rod_piece)


def box(name, w=45, d=25.4, h=45, bore_d=19.05, edge_r=5):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    body = s3d.fillet(body, edge_r, edges="all")
    s3d.hole(body, bore_d, on=s3d.local(body, -0.36, 0, -1.27, rx=90))
    return body


def rod(name, d=17.39, length=130, bore_d=6.76, count=32):
    radius = d / 2
    root = radius - 0.8
    pitch = length / count
    prof = [(0, -length / 2), (radius, -length / 2)]
    for k in range(count):
        center = -length / 2 + (k + 0.5) * pitch
        prof.extend(
            [
                (radius, center - pitch * 0.30),
                (root, center - pitch * 0.08),
                (root, center + pitch * 0.08),
                (radius, center + pitch * 0.30),
            ]
        )
    prof.extend([(radius, length / 2), (0, length / 2)])
    body = s3d.revolve(name, prof)
    s3d.hole(body, bore_d)
    return s3d.at(body, rx=90)
