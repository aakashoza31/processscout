import math

import sand3d as s3d


def bathroom_cabinet():
    cabinet_shell = cabinet_shell_body()
    hinged_door = door_leaf(cabinet_shell, "hinged_door", x=-12.74, y=-9.25, z=0.5)
    return s3d.assembly("bathroom_cabinet", cabinet_shell, hinged_door)


def door_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hinged_door = s3d.at(hinged_door_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", hinged_door, frame, kind="continuous")
    return hinged_door


def cabinet_shell_body():
    cabinet_shell_piece = pensilebagno_godmorgon_1anta_l14w30h96_struttura("cabinet_shell_piece")
    cabinet_shell_piece = s3d.transform(cabinet_shell_piece, x=-0.17, y=0.48, z=48, rz=13.6)
    return s3d.group("cabinet_shell", cabinet_shell_piece)


def hinged_door_body(name):
    hinged_door_piece = cabinet_door(f"{name}_piece")
    hinged_door_piece = s3d.transform(hinged_door_piece, x=14.5, y=-0.5, z=47.5)
    return s3d.group(name, hinged_door_piece)


def cabinet_door(name):
    return s3d.extrude(name, s3d.rect(29.0, 1.0), 95.0, both=True)


def pensilebagno_godmorgon_1anta_l14w30h96_struttura(
    name, w=30, d=13, h=96, side_t=1, back_t=2, cap_t=1.25, shelf_t=0.5, shelf_pitch=23.5
):
    back = s3d.at(s3d.extrude(name, s3d.rect(w, back_t), h, both=True), y=(d - back_t) / 2)
    side = s3d.at(s3d.extrude("side", s3d.rect(side_t, d), h, both=True), x=(w - side_t) / 2)
    other_side = s3d.transform(s3d.copy(side), mirror="x")
    cap = s3d.at(
        s3d.extrude("cap", s3d.rect(w - 2 * side_t, d - back_t), cap_t, both=True),
        y=-back_t / 2,
        z=(h - cap_t) / 2,
    )
    other_cap = s3d.transform(s3d.copy(cap), mirror="z")
    shelves = shelf_pattern(w - 2 * side_t, d - back_t, shelf_t, shelf_pitch, back_t)
    return s3d.join(back, side, other_side, cap, other_cap, shelves)


def shelf_pattern(width, depth, thickness, pitch, back_thickness):
    shelf = s3d.extrude("shelf", s3d.rect(width, thickness), depth, both=True)
    plane = s3d.Frame((0, -back_thickness / 2, 0), normal=(0, -1, 0))
    return s3d.at(shelf, on=s3d.grid(1, 3, 0, pitch, on=plane))
