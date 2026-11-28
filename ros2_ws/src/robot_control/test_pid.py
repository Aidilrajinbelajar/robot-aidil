from pid import PID


def test_proportional_only():
    pid = PID(kp=2.0, ki=0.0, kd=0.0)
    assert pid.update(setpoint=10.0, measurement=0.0, dt=0.1) == 20.0


def test_zero_error_gives_zero_output():
    pid = PID(kp=1.0, ki=0.5, kd=0.1)
    assert pid.update(setpoint=5.0, measurement=5.0, dt=0.1) == 0.0


def test_output_saturation():
    pid = PID(kp=100.0, ki=0.0, kd=0.0, out_min=-80.0, out_max=80.0)
    assert pid.update(setpoint=10.0, measurement=0.0, dt=0.1) == 80.0
    assert pid.update(setpoint=-10.0, measurement=0.0, dt=0.1) == -80.0
