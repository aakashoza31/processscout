import math

import sand3d as s3d


def utility_tray():
    tray = tray_body()
    mast_carriage = carriage(tray, "mast_carriage", x=-370, y=-470, z=4)
    return s3d.assembly("utility_tray", tray, mast_carriage, mast_carriage=mast_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    mast = s3d.at(mast_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", mast, frame, kind="prismatic", range=(-4, 0))
    return mast


def tray_body():
    side_rail_1 = s3d.transform(side_rail("side_rail_1_piece"), x=-475, y=0, z=53, rx=0, ry=0, rz=0)
    tray_floor_piece = s3d.transform(tray_floor("tray_floor_piece"), x=0, y=0, z=1.5, rx=0, ry=0, rz=0)
    end_stop_piece = s3d.transform(end_stop("end_stop_piece"), x=0, y=480, z=43, rx=0, ry=0, rz=90)
    side_rail_2 = s3d.transform(side_rail("side_rail_2_piece"), x=475, y=0, z=53, rx=0, ry=0, rz=0)
    mast_sleeve_piece = s3d.transform(
        tube("mast_sleeve_piece", d=48.4, length=100, bore=44.4), x=-370, y=-470, z=53, rx=90, ry=0, rz=0
    )
    return s3d.group("tray", side_rail_1, tray_floor_piece, end_stop_piece, side_rail_2, mast_sleeve_piece)


def mast_carriage_body(name):
    mast_carriage_piece = s3d.transform(
        tube(f"{name}_piece", d=42.5, length=1300, bore=38.9), x=0, y=0, z=650, rx=90, ry=0, rz=0
    )
    return s3d.group(name, mast_carriage_piece)


def side_rail(name, width=150, length=1000, height=100):
    outer = s3d.extrude(name, s3d.rect(width, height), length, both=True)
    inner = s3d.extrude("inner", s3d.rect(width - 6.4, height - 6.4), length + 2, both=True)
    hollow = s3d.cut(outer, inner)
    return s3d.transform(hollow, rx=90)


def tray_floor(name):
    return s3d.extrude(name, s3d.rect(1100.0, 1000.0), 3.0, both=True)


def end_stop(name, w=40, length=800, h=80, wall=2):
    outer = s3d.extrude(name, s3d.rect(w, h), length, both=True)
    inner = s3d.extrude("inner opening", s3d.rect(w - 2 * wall, h - 2 * wall), length + 2 * wall, both=True)
    inner = s3d.transform(inner, rx=90)
    outer = s3d.transform(outer, rx=90)
    return s3d.cut(outer, inner)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, rx=90)
