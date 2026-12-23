# how long the compositor takes per picture when the program itself draws almost nothing
import gi,time,sys,os
gi.require_version("Gtk","3.0"); gi.require_version("Gdk","3.0")
from gi.repository import Gtk,Gdk,GLib
area=sys.argv[1]; n=0; own=0
pid=int(sys.argv[2])
def cpu(): f=open(f"/proc/{pid}/stat").read().rsplit(")",1)[1].split(); return int(f[11])/100,int(f[12])/100
w=Gtk.Window(); w.set_app_paintable(True); w.fullscreen()
def draw(_,cr):
    global n,own; a=time.monotonic(); n+=1; cr.set_source_rgb((n%7)/7,.4,.6); cr.paint(); own+=time.monotonic()-a; return True
w.connect("draw",draw)
def tick(*_):
    w.queue_draw() if area=="full" else w.queue_draw_area(0,0,320,200); return True
w.add_tick_callback(tick); w.show_all()
def start():
    global n,own,c0,t0; n=0; own=0; c0=cpu(); t0=time.monotonic(); GLib.timeout_add(5000,end)
def end():
    e=time.monotonic()-t0; c=cpu(); print(f"{area}: {n/e:.1f}/s, own drawing {own/n*1000:.1f} ms, labwc user {(c[0]-c0[0])/n*1000:.0f} ms + kernel {(c[1]-c0[1])/n*1000:.0f} ms per picture",flush=True); os._exit(0)
GLib.timeout_add(1500,start); Gtk.main()
