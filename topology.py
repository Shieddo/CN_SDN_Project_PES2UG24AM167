from mininet.net import Mininet
from mininet.topo import Topo
from mininet.cli import CLI

class MyTopo(Topo):
    def build(self):
        # Create hosts
        h1 = self.addHost('h1')
        h2 = self.addHost('h2')
        h3 = self.addHost('h3')

        # Create switch
        s1 = self.addSwitch('s1')

        # Add links
        self.addLink(h1, s1)
        self.addLink(h2, s1)
        self.addLink(h3, s1)

if __name__ == '__main__':
    topo = MyTopo()

    # No controller, using OVS standalone mode
    net = Mininet(topo=topo, controller=None)

    net.start()

   # Set switch to standalone mode (acts like normal switch)
    for s in net.switches:
        s.cmd('ovs-vsctl set-fail-mode %s standalone' % s.name)

    print("Network running...")
    CLI(net)

    net.stop()
