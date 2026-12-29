
import pandapower
import pandapower.networks
import warnings


#Import variables
from pandapower.create import (
    create_buses,
    create_ext_grid,
    create_gen,
    create_lines,
    create_sgen,
    create_switch,
    create_transformer,
)
from pandapower.networks import pandapowerNet
from pandapower.run import runpp
from pandapower.shortcircuit import calc_sc

warnings.simplefilter(action="ignore", category=FutureWarning)


#Define simple 4-bus open ring network connected by a transformer & 2 lines with one open sectioning point
def ring_network():
    net = pandapowerNet(name="shortcircuit")
    (b1,) = create_buses(net, 1, 220)
    b2, b3, b4 = create_buses(net, 3, 110)
    create_ext_grid(net, b1, s_sc_max_mva=100.0, s_sc_min_mva=80.0, rx_min=0.20, rx_max=0.35)
    create_transformer(net, b1, b2, "100 MVA 220/110 kV")
    _, l2, _ = create_lines(
        net, [b2, b3, b4], [b3, b4, b2], std_type="N2XS(FL)2Y 1x120 RM/35 64/110 kV", length_km=[15, 12, 10]
    )
    create_switch(net, b4, l2, closed=False, et="l")
    return net

#Load the Network and Calculate the Maximum short-circuit currents with the calc_sc (calculate short circuit) function
net = ring_network()
calc_sc(net, case="max", ip=True, ith=True, branch_results=True)
net.res_bus_sc