import sand3d as s3d
import math


def smartphone():
    part_b = part_b_body()
    case_shell = shell(part_b, "case_shell", x=-66.1, y=-0.24, z=6.51, rx=-90)
    return s3d.assembly("smartphone", part_b, case_shell, case_shell=case_shell)


def shell(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    case_shell = s3d.at(case_shell_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", case_shell, frame, kind="prismatic", range=(-7.3, 7.3))
    s3d.joint(f"{name}_spin", case_shell, frame, kind="continuous")
    return case_shell


def part_b_body():
    display_piece = s3d.transform(display("part_b_display"), x=-0.45, y=-0.24, z=9.61, rx=0, ry=0, rz=0)
    phone_back_piece = s3d.transform(phone_back("part_b_phone_back"), x=-0.45, y=-0.24, z=6.11, rx=0, ry=0, rz=0)
    return s3d.group("part_b_body", display_piece, phone_back_piece)


def case_shell_body(name):
    case_shell_piece = s3d.transform(phone_case(f"{name}_piece"), x=66.14, y=0.9, z=0.24, rx=0, ry=-90, rz=90)
    return s3d.group(name, case_shell_piece)


def display(name):
    return s3d.extrude(name, s3d.rect(106.3, 60.3), 0.5, both=True)


def phone_back(name, w=139.65, d=68.65, t=7.5):
    corner = t * 1.25
    edge = t * 0.447
    body = s3d.extrude(name, s3d.rect(w, d, r=corner), t, both=True)
    s3d.fillet(body, edge, edges="top bottom")
    panel_w = w - 8
    panel_d = d - 8
    panel = s3d.rect(panel_w, panel_d)
    s3d.pocket(body, panel, depth=0.12, on=s3d.bbox(body, "+Z"))
    s3d.pocket(body, s3d.circle(10), depth=0.18, on=s3d.bbox(body, "+Z").move(y=-d / 2 + 11))
    return body


def phone_case(name, w=73.38, l=143.93, h=11.25):
    corner = w * 0.20
    wall = h * 0.16
    floor = h * 0.16
    shell = s3d.extrude(name, s3d.rect(w, l, r=corner), h, both=True)
    cavity = s3d.extrude("cavity", s3d.rect(w - 2 * wall, l - 2 * wall, r=corner - wall), h - floor, both=True)
    cavity = s3d.at(cavity, z=floor / 2)
    shell = s3d.cut(shell, cavity)
    camera = s3d.extrude("camera_cut", s3d.rect(w * 0.31, l * 0.09, r=2), h + 2, both=True)
    camera = s3d.at(camera, x=w * 0.27, y=l * 0.40)
    shell = s3d.cut(shell, camera)
    return shell
