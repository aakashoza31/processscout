import sand3d as s3d
import math


def display_table():
    table_structure = table_structure_body()
    left_table_washer = table_washer(table_structure, "left_table_washer", x=-490.91, y=548.93, z=996.02, rx=-180)
    right_table_washer = table_washer(
        table_structure, "right_table_washer", x=1250.88, y=546.8, z=966.95, range=(-951.8, 976.7)
    )
    right_panel = panel(table_structure, "right_panel", x=-490.91, y=548.93, z=1474.09)
    left_panel = panel(
        table_structure, "left_panel", x=1250.88, y=546.8, z=1420.27, rx=180, rz=180, range=(-49.7, 959.8)
    )
    right = panel_support(right_panel, "right", x=674, rx=180)
    left = panel_support(
        left_panel, "left", x=674, z=6.19, rod_range=(-7.5, 0), washer_range=(-919.4, 947.6), washer_z=475.3
    )
    return s3d.assembly(
        "display_table", table_structure, left_table_washer, right_table_washer, right_panel, left_panel, right, left
    )


def table_washer(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-919.4, 1009.1)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    washer_ob = s3d.at(washer_body(name), on=frame)
    s3d.joint(f"{name}_slide", washer_ob, frame, kind="prismatic", range=range)
    s3d.joint(f"{name}_spin", washer_ob, frame, kind="continuous")
    return washer_ob


def panel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-1013.6, 0)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    panel_ob = s3d.at(panel_body(name), on=frame)
    s3d.joint(f"{name}_slide", panel_ob, frame, kind="prismatic", range=range)
    s3d.joint(f"{name}_spin", panel_ob, frame, kind="continuous")
    return panel_ob


def panel_support(
    parent, stem, x=0, y=0, z=0, rx=0, ry=0, rz=0, rod_range=(-1.3, 0), washer_z=478.16, washer_range=(-922.2, 944.8)
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rod = s3d.at(rod_body(f"{stem}_rod"), on=frame)
    s3d.joint(f"{stem}_rod_slide", rod, frame, kind="prismatic", range=rod_range)
    s3d.joint(f"{stem}_rod_spin", rod, frame, kind="continuous")
    washer_frame = s3d.local(rod, 0, 0, washer_z, 0, 0, 0)
    washer_ob = s3d.at(washer_body(f"{stem}_washer"), on=washer_frame)
    s3d.joint(f"{stem}_washer_slide", washer_ob, washer_frame, kind="prismatic", range=washer_range)
    s3d.joint(f"{stem}_washer_spin", washer_ob, washer_frame, kind="continuous")
    return s3d.assembly(stem, rod, washer_ob, rod=rod, washer=washer_ob)


def table_structure_body():
    table_piece = s3d.transform(table("table_piece"), x=-375.91, y=-124.03, z=375.02)
    support_rod_1 = s3d.transform(support_rod("support_rod_1"), x=1250.88, y=546.8, z=941.55)
    support_rod_2 = s3d.transform(support_rod("support_rod_2"), x=-490.91, y=548.93, z=996.02)
    return s3d.group("table_structure", table_piece, support_rod_1, support_rod_2)


def washer_body(name):
    washer_piece = s3d.transform(washer(f"{name}_piece"), z=-14.13)
    return s3d.group(name, washer_piece)


def panel_body(name):
    panel_piece = s3d.transform(display_panel(f"{name}_piece"), x=337)
    return s3d.group(name, panel_piece)


def rod_body(name):
    rod_piece = s3d.transform(support_rod(f"{name}_piece"), z=475.3)
    return s3d.group(name, rod_piece)


def table(name, w=1800, d=900, h=750, top_t=25, leg_d=60, leg_len=725, leg_y=390):
    leg_x = w / 2 - leg_d / 2
    top = s3d.at(s3d.extrude("top", s3d.rect(w, d), top_t, both=True), z=h / 2 - top_t / 2)
    legs = s3d.at(s3d.cylinder("leg", leg_d, leg_len), on=s3d.grid(2, 2, 2 * leg_x, 2 * leg_y), z=-leg_len / 2)
    s3d.join(top, legs)
    return top


def support_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(25.0), 1869.0, both=True))


def washer(name):
    ob = s3d.extrude(name, s3d.circle(50.0), 2.0, both=True)
    s3d.hole(ob, 25.0)
    return s3d.at(ob)


def display_panel(name, w=674, d=30, h=921):
    web = s3d.extrude(name, s3d.rect(w, d / 2), h, both=True)
    end_depth = d / 4
    end_width = w
    end_height = h / 22
    top = s3d.at(
        s3d.extrude("end", s3d.rect(end_width, end_depth), end_height, both=True), y=-d / 4, z=h / 2 - end_height / 2
    )
    bottom = s3d.at(s3d.copy(top), z=-h / 2 + end_height / 2)
    s3d.join(web, top, bottom)
    return web
