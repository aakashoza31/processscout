import sand3d as s3d


def pivoting_support():
    upper_post_mount = upper_post_mount_body()
    pivot_pin_carrier = pin(upper_post_mount, "pivot_pin_carrier", x=12.53, y=-0.05, z=190.01)
    base_body_instance = bracket(pivot_pin_carrier, "base_body", z=-190, rx=180)
    return s3d.assembly("pivoting_support", upper_post_mount, pivot_pin_carrier, base_body_instance)


def pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carrier = s3d.at(pivot_pin_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", carrier, frame, kind="continuous")
    return carrier


def bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bracket_body = s3d.at(base_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", bracket_body, frame, kind="continuous")
    return bracket_body


def upper_post_mount_body():
    upper_post_piece = upper_post("upper_post")
    upper_post_piece = s3d.transform(upper_post_piece, x=12.53, y=-0.05, z=240.01)
    return s3d.group("upper_post_mount", upper_post_piece)


def pivot_pin_carrier_body(name):
    pivot_pin_carrier_piece = pivot_pin(f"{name}_piece")
    pivot_pin_carrier_piece = s3d.transform(pivot_pin_carrier_piece, x=0, y=0, z=0, rx=0, ry=0, rz=0)
    return s3d.group(name, pivot_pin_carrier_piece)


def base_body(name):
    base_body_piece = base(f"{name}_piece")
    base_body_piece = s3d.transform(base_body_piece, x=-12.5, y=0, z=-95, rx=180, ry=0, rz=0)
    return s3d.group(name, base_body_piece)


def upper_post(name, width=10, depth=30, height=100, bore_d=5):
    post = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    s3d.hole(post, bore_d, on=(0, 0, -height / 2), depth=10)
    point = s3d.at(s3d.cone("drill_point", bore_d, bore_d / 2, d2=0), z=-height / 2 + 10 + bore_d / 2)
    s3d.cut(post, point)
    return post


def base(name, w=35, d=30, h=190):
    post_w = 10
    post = s3d.at(s3d.extrude("post", s3d.rect(post_w, d), h, both=True), x=12.5)
    ledge_t = 5
    ledge_w = w - post_w
    lower = s3d.at(s3d.extrude("lower ledge", s3d.rect(ledge_w, d), ledge_t, both=True), x=-5, z=-87.5)
    upper = s3d.at(s3d.extrude("upper ledge", s3d.rect(ledge_w, d), ledge_t, both=True), x=-5, z=-70.5)
    s3d.join(post, lower, upper)
    s3d.hole(post, 5, depth=10, on=s3d.local(post, 0, 0, 90))
    return post


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(4.9), 10.0, both=True))
