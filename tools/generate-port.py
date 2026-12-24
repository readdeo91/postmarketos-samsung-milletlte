import re,sys
src,out,lkdts=sys.argv[1:4]
s=open(src).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep('#include "qcom-msm8226.dtsi"\n','#include "msm8926.dtsi"\n')
rep('Samsung Galaxy Tab 4 8.0 Wi-Fi','Samsung Galaxy Tab 4 8.0 LTE')
rep('"samsung,milletwifi", "qcom,apq8026"','"samsung,milletlte", "qcom,msm8926", "qcom,msm8226"')
# backlight enable: GPIO 56 on LTE (74 on Wi-Fi)
rep('gpio = <&tlmm 74 GPIO_ACTIVE_HIGH>;','gpio = <&tlmm 56 GPIO_ACTIVE_HIGH>;')
rep('pins = "gpio74";','pins = "gpio56";')
# charger interrupt: GPIO 119 on LTE (115 on Wi-Fi), but the kernel's pin driver
# only knows GPIO 0-116 and the charger then fails to start. It is optional.
rep('\t\tinterrupts-extended = <&tlmm 115 IRQ_TYPE_EDGE_FALLING>;\n\n\t\tpinctrl-0 = <&charger_int_default_state>;\n\t\tpinctrl-names = "default";\n','\t\t/* Interrupt is GPIO 119, which pinctrl-msm8226 does not support */\n')
s,n=re.subn(r'\tcharger_int_default_state: .*?\n\t\};\n\n','',s,count=1,flags=re.S); assert n==1
# Backlight: brightness from the register instead of the panel's signal, start at half
rep('\t\t\tdev-ctrl = /bits/ 8 <0x80>;\n\t\t\tinit-brt = /bits/ 8 <0x3f>;\n','\t\t\t/* Brightness from the register, not from the panel\'s signal */\n\t\t\tdev-ctrl = /bits/ 8 <0x85>;\n\t\t\tinit-brt = /bits/ 8 <0x80>;\n')
# Card slot: ask for enough power. Without this the card is found but cannot be read
for l,lo,new in (('l18','2950000','\t\t\t/* Without this the card is found but cannot be read */\n\t\t\tregulator-system-load = <200000>;\n'),('l21','1800000','')):
    a=f'\t\tpm8226_{l}: {l} {{\n\t\t\tregulator-min-microvolt = <{lo}>;\n\t\t\tregulator-max-microvolt = <2950000>;\n'
    rep(a,a+'\n'+new+'\t\t\tregulator-allow-set-load;\n')
regions=[('','framebuffer@3200000',0x03200000,0x800000),('mpss_region: ','mpss@8000000',0x08000000,0x5100000),
('mba_region: ','mba@d100000',0x0d100000,0x100000),('wcnss_region: ','wcnss@d200000',0x0d200000,0x700000),
('adsp_region: ','adsp@dc00000',0x0dc00000,0x1900000),('','venus@f500000',0x0f500000,0x400000),
('smem_region: ','smem@fa00000',0x0fa00000,0x100000),('','reserved@fb00000',0x0fb00000,0x260000),
('','rfsa@fd60000',0x0fd60000,0x20000),('','rmtfs@fd80000',0x0fd80000,0x180000),('','tz@ff00000',0x0ff00000,0x800000)]
b='\treserved-memory {\n\t\t#address-cells = <1>;\n\t\t#size-cells = <1>;\n\t\tranges;\n'
prev=0
for l,n,a,z in regions:
    assert a>=prev,n; prev=a+z
    b+=f'\n\t\t{l}{n} {{\n'
    if n.startswith('rmtfs'): b+='\t\t\tcompatible = "qcom,rmtfs-mem";\n'
    if n.startswith('tz'): b+='\t\t\t/* Secure world; LTE only, see downstream memory_hole */\n'
    b+=f'\t\t\treg = <0x{a:08x} 0x{z:x}>;\n\t\t\tno-map;\n'
    if n.startswith('rmtfs'): b+='\n\t\t\tqcom,client-id = <1>;\n'
    b+='\t\t};\n'
s,n=re.subn(r'\treserved-memory \{\n.*?\n\t\};\n',lambda m:b+'\t};\n',s,count=1,flags=re.S); assert n==1
# Not needed for a photo frame; broken digitizer could send ghost touches
rep('\ttouchscreen@48 {\n','\ttouchscreen@48 {\n\t\t/* Digitizer is physically broken on this unit */\n\t\tstatus = "disabled";\n\n')
m=re.search(r'&modem \{.*?\n\};\n',s,re.S); assert m
s=s.replace(m.group(0),'&modem {\n\tmx-supply = <&pm8226_l3>;\n\tpll-supply = <&pm8226_l8>;\n\tmss-supply = <&pm8226_s5>;\n\n\t/* Cellular is not used */\n\tstatus = "disabled";\n};\n')
open(out,'w').write(s)
k=open(lkdts).read()
ids='qcom,msm-id = <0xC808FF01 2 0x10001>;'; assert k.count(ids)==1
k=k.replace(ids,'qcom,msm-id = '+',\n\t\t      '.join(f'<0xC808FF01 {r} 0x10001>' for r in range(5))+';')
i=k.index('\tmatisselte {'); node=k[i:k.rindex('};')]
new=node.replace('matisselte {','milletlte {').replace('Tab 4 10.1 LTE (SM-T535)','Tab 4 8.0 LTE (SM-T335)').replace('"samsung,matisselte", "samsung,matisse"','"samsung,milletlte", "samsung,millet"').replace('"T535*"','"T335*"')
new,c=re.subn(r'lk2nd,dtb-files = .*?;','lk2nd,dtb-files = "qcom-msm8926-samsung-milletlte";',new); assert c==1 and 'matisse' not in new
j=k.rindex('};'); k=k[:j].rstrip('\n')+'\n\n'+'\t/* rev 0 - 4 */\n'+new+k[j:]
open(lkdts,'w').write(k)
