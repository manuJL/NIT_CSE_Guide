#!/usr/bin/env python3
"""Catalogue of every CY-101 question. Run: python3 -I qdb.py  -> writes gen/*.tex"""
import os,sys
HERE=os.path.dirname(os.path.abspath(__file__)); G=os.path.join(HERE,'gen')
# code: (long name, short name, type, time, marks, source file)
P={
'M19':('Mid-sem September 2019','Mid Sep 2019','mid','1.5 h, 30 marks','question paper 1st year - Paper5.pdf'),
'M22a':('Mid-sem May 2022','Mid May 2022','mid','1.5 h, 30 marks','Image to pdf - Paper 7.pdf'),
'M22b':('Mid-sem December 2022','Mid Dec 2022','mid','1.5 h, 30 marks','New Doc 01-11-2023 - Mid Sem. 2022-23.pdf'),
'M23a':('Mid-sem May 2023','Mid May 2023','mid','1.5 h, 30 marks','New Doc 05-20-2023 - Paper 4.pdf'),
'M23b':('Mid-sem October 2023','Mid Oct 2023','mid','1.5 h, 30 marks','MID SEM 2023(NEW).pdf'),
'M24a':('Mid-sem February 2024','Mid Feb 2024','mid','1.5 h, 30 marks','MID SEM 2024.pdf'),
'M24b':('Mid-sem October 2024','Mid Oct 2024','mid','1.5 h, 30 marks','MID SEM 2024-25.pdf'),
'M25b':('Mid-sem October 2025','Mid Oct 2025','mid','1.5 h, 30 marks','MID SEM 2025-26.pdf'),
'M26a':('Mid-sem February 2026','Mid Feb 2026','mid','1.5 h, 30 marks','MID SEM 2026.pdf'),
'M26b':('Mid-sem September 2026','Mid Sep 2026','mid','1.5 h, 30 marks','MID SEM 2026-27.pdf'),
'E19':('End-sem November/December 2019','End Dec 2019','end','3 h, 50 marks','question paper 1st year - Paper6.pdf'),
'E21a':('End-sem March 2021','End Mar 2021','end','2 h, 50 marks','Cy-101 End term March2021 - PAPER 2.pdf'),
'E21b':('End-sem July 2021','End Jul 2021','end','2 h, 50 marks','CY-101 end sem July 2021 - PAPER 1.pdf'),
'E3':('End-sem, undated, odd semester (Paper 3)','End undated','end','2 h, 50 marks','PAPER 3.pdf'),
'E23a':('End-sem February 2023','End Feb 2023','end','3 h, 50 marks','New Doc 02-24-2023 - End Sem2022-23.pdf'),
'E23b':('End-sem June 2023','End Jun 2023','end','3 h, 50 marks','New Doc 06-28-2023 - Paper 8.pdf'),
'E23c':('End-sem December 2023','End Dec 2023','end','3 h, 50 marks','END SEM 2023(NEW).pdf'),
'E24a':('End-sem April--May 2024','End May 2024','end','3 h, 50 marks','END SEM 2024.pdf'),
'E24b':('End-sem December 2024','End Dec 2024','end','3 h, 50 marks','END SEM 2024-25.pdf'),
'E25a':('End-sem April--May 2025','End May 2025','end','3 h, 50 marks','END SEM 2025.pdf'),
'E25b':('End-sem December 2025','End Dec 2025','end','3 h, 50 marks','END SEM 2025-26.pdf'),
'E26a':('End-sem April--May 2026','End May 2026','end','3 h, 50 marks','END SEM 2026.pdf'),
}
# paper -> [(question number, marks, [keys])]
Q={
'M19':[('1','2',['W07']),('2','2',['W05b']),('3','2',['W07c']),('4','2',['W06z']),('5','2',['U20']),('6','2',['U04']),('7','2',['U13','U15']),('8','2',['U07']),('9','2',['U06','U09']),('10','2',['U02']),('11','2',['C08']),('12','2',['C14']),('13(a)','1',['C05']),('13(b)','1',['C09']),('14','2',['C04']),('15','2',['C02'])],
'M22a':[('1','2',['U06','U07']),('2','2',['C12']),('3','2',['U09']),('4(i)','1',['C08']),('4(ii)','1',['I01']),('5','2',['U14']),('6','2',['C05']),('7','2',['T01']),('8','2',['C19']),('9','2',['T03','T05']),('10','2',['I07']),('11','5',['C01','C02']),('12','5',['I02'])],
'M22b':[('1','2',['U04']),('2','2',['C05']),('3','2',['U05']),('4(i)','1',['C16']),('4(ii)','1',['C19']),('5','2',['U14']),('6','2',['C20']),('7','2',['T01']),('8','2',['C18']),('9','2',['T03','T05']),('10','2',['I07']),('11','5',['C01','C02']),('12','5',['I01','I02','I05'])],
'M23a':[('1','2',['I06']),('2','2',['U04','U03']),('3','2',['C07']),('4','2',['I01']),('5','2',['C19']),('6','2',['U06','U07']),('7','2',['T03']),('8','2',['C17']),('9(i)','1',['C08']),('9(ii)','1',['T02']),('10','2',['I03','I04']),('11','5',['C02','C01']),('12','5',['U12','U14'])],
'M23b':[('1','3',['U01','U05']),('2','3',['I01','I09']),('3','3',['N01','N05','N02']),('4','3',['B01','B02']),('5','3',['B06']),('6(i)','1',['B07']),('6(ii)','1',['I05']),('6(iii)','1',['C05']),('7','3',['C02']),('8','3',['U13','U16']),('9','3',['C05']),('10(a)','1.5',['U02']),('10(b)','1.5',['I02'])],
'M24a':[('1','3',['U06','U07']),('2','3',['I01','I02']),('3','3',['N01','N02']),('4','3',['B01','B02']),('5','3',['B06']),('6(a)','1',['U09']),('6(b)','1',['B03']),('6(c)','1',['C10']),('7','3',['C02']),('8','3',['U13','U17']),('9','3',['C05','C06']),('10','3',['N06'])],
'M24b':[('1','3',['U13','U18']),('2','3',['U05','U04']),('3','3',['I10']),('4','3',['B01','B02']),('5','3',['B06']),('6(i)','1.5',['U09']),('6(ii)','1.5',['C16']),('7','3',['C01']),('8','3',['C18']),('9','3',['I03','I05']),('10','3',['C05'])],
'M25b':[('I(i)','2',['C12']),('I(ii)','2',['C18']),('I(iii)','2',['B06']),('I(iv)','2',['C17']),('I(v)','2',['B01']),('II(i)','2',['U03']),('II(ii)','2',['U19']),('II(iii)','2',['I10']),('II(iv)','2',['I12']),('II(v)','2',['N02']),('III(i)','5',['B02']),('III(ii)(a)','2.5',['N01','N07']),('III(ii)(b)','2.5',['I02'])],
'M26a':[('1(i)','1.5',['I11']),('1(ii)','1.5',['C18']),('2','3',['N02','N04']),('3','3',['C02','C15']),('4','3',['B06']),('5(i)','1.5',['B03']),('5(ii)','1.5',['C20']),('6(i)','1.5',['B08']),('6(ii)','1.5',['U09']),('7(i)','1.5',['U14']),('7(ii)','1.5',['U07']),('8','3',['N06']),('9','3',['U04','U03']),('10(i)','1',['I01']),('10(ii)','1',['I09']),('10(iii)','1',['I05'])],
'M26b':[('1','3',['U01','U04']),('2','3',['I01','I06']),('3','3',['B01','B03']),('4','3',['B06']),('5','3',['C01','C11']),('6','3',['U13','U14']),('7','3',['C05','C06']),('8(a)','1.5',['U08']),('8(b)','1.5',['I02']),('9(i)','2',['B07']),('9(ii)','2',['I05']),('9(iii)','2',['C08'])],
'E19':[('1','2',['W10']),('2','2',['W11']),('3','2',['W12']),('4','2',['C18']),('5','2',['C12']),('6','2',['W03']),('7','2',['C20']),('8','2',['W09']),('9','2',['W13']),('10','2',['X03']),('11','2',['X02']),('12','2',['I12']),('13','2',['U10']),('14','2',['I07']),('15','2',['U03']),('16','5',['T01','T03','T04']),('17','5',['A01','A02']),('18','5',['W14']),('19(a)','3',['W01']),('19(b)','2',['W03'])],
'E21a':[('1(a)','2',['C04']),('1(b)','2',['W11']),('1(c)','2',['U03']),('1(d)','2',['I17']),('1(e)','2',['T03']),('1(f)','2',['W12b']),('2(a)','3',['C21']),('2(b)','3',['W10']),('2(c)','3',['X01','X02']),('2(d)','3',['I16']),('2(e)','3',['X04']),('2(f)','3',['C12']),('3(a)','7',['W08']),('3(b)','3',['W09']),('4(a)','5',['W02']),('4(b)','3',['W04']),('4(c)','2',['U25'])],
'E21b':[('1(a)','3',['C20']),('1(b)','3',['I07','I08']),('1(c)','3',['W13']),('1(d)','3',['U13','U12']),('1(e)','3',['W08']),('1(f)','3',['W10']),('1(g)','3',['U03']),('1(h)','3',['W09']),('1(i)','3',['X04']),('1(j)','3',['W01']),('2(a)','5',['A01','A02']),('2(b)','5',['W03']),('3(a)','5',['C12','C18']),('3(b)','5',['T01','T05'])],
'E3':[('1(a)','2',['X02']),('1(b)','2',['W09']),('1(c)','2',['W03']),('1(d)','2',['U11']),('1(e)','2',['X05']),('2(a)','2',['W12b']),('2(b)','2',['C13']),('2(c)','2',['W13']),('2(d)','2',['X04']),('2(e)','2',['I07']),('3(a)','4',['W10']),('3(b)','4',['C05','C12']),('3(c)','4',['C21']),('3(d)','4',['W03']),('4(a)','5',['T01','T03','T04']),('4(b)','5',['A01','A02']),('4(c)','5',['W01']),('5','4',['W14'])],
'E23a':[('1','3',['X01']),('2','3',['I01','I06']),('3','3',['C22']),('4','3',['W11']),('5','3',['U01','U09']),('6','3',['C04','C23']),('7','3',['W09']),('8','3',['W12v']),('9','3',['W10']),('10','3',['W06']),('11(a)','2',['T05']),('11(b)','3',['W03','W14','X04']),('12','5',['A01','A02']),('13(a)','3',['W01']),('13(b)','2',['W03']),('14(a)','2',['C12']),('14(b)','3',['W05'])],
'E23b':[('1','3',['W10']),('2','3',['W11']),('3','3',['W12']),('4','3',['C12']),('5','3',['C20']),('6','3',['W09']),('7','3',['C02','C03']),('8','3',['X03']),('9','3',['X02']),('10','3',['W01']),('11(a)','2',['I12']),('11(b)','3',['I07']),('12(a)','2',['T01','T04']),('12(b)','3',['W06','W14','U13']),('13','5',['A01','A02']),('14','5',['W03'])],
'E23c':[('1','3',['U06','U08']),('2','3',['C01','C12']),('3','3',['X08']),('4','3',['C20']),('5','3',['A03']),('6','3',['B03']),('7','3',['X03']),('8','3',['X07']),('9','3',['I14']),('10','3',['U24']),('11','5',['T01','T03','T04']),('12','5',['G01']),('13(a)','2.5',['N01']),('13(b)','2.5',['X11']),('14','5',['P01','P02'])],
'E24a':[('1','3',['C14']),('2','3',['U13','U21']),('3','3',['C11']),('4','3',['X09']),('5','3',['X12']),('6','3',['A01']),('7','3',['B02']),('8','3',['X01']),('9','3',['X11']),('10','3',['I05','I13']),('11','5',['G01']),('12','5',['T01','T03','T05']),('13(a)','2',['P03']),('13(b)','3',['P04']),('14(a)','2.5',['N05']),('14(b)','2.5',['B05'])],
'E24b':[('1','3',['C14']),('2','3',['X07']),('3','3',['C04']),('4','3',['X12']),('5','3',['A03']),('6','3',['B02']),('7','3',['X06']),('8','3',['C11']),('9(a)','1.5',['N01','N05']),('9(b)','1.5',['G03']),('10','3',['I18','I14']),('11','5',['G01']),('12(a)','3',['T01','T04']),('12(b)','2',['T05']),('13','5',['P01','P04']),('14(a)','2',['N06']),('14(b)','1.5',['U02']),('14(c)','1.5',['I02'])],
'E25a':[('1','3',['U06','U22']),('2','3',['N03','N02']),('3','3',['X07']),('4','3',['B09']),('5','3',['X01','X03']),('6','3',['C12']),('7','3',['T03']),('8','3',['X11']),('9','3',['I03','I15']),('10','3',['B06']),('11(a)','2.5',['X08']),('11(b)','2.5',['X10']),('12','5',['A01']),('13','5',['P01','P02']),('14(a)','2.5',['N01','N05']),('14(b)','2.5',['C17'])],
'E25b':[('I(i)','3',['X05']),('I(ii)','3',['C03']),('I(iii)','3',['N05','N08']),('I(iv)','3',['C13']),('II(i)','3',['U23']),('II(ii)','3',['N01','N09']),('II(iii)','3',['U02']),('II(iv)','3',['I01','I07']),('II(v)','3',['T01']),('II(vi)','3',['A02']),('III(i)(a)','2.5',['G02']),('III(i)(b)','2.5',['X08']),('III(ii)','5',['P01','P02']),('III(iii)','5',['B04']),('III(iv)','5',['X13'])],
'E26a':[('1','3',['C14']),('2','3',['U13','U21']),('3','3',['C11']),('4','3',['X09']),('5','3',['X12']),('6','3',['A01']),('7','3',['B02']),('8(a)','1',['X03']),('8(b)','2',['X04']),('9','3',['X11']),('10(a)','1.5',['I13']),('10(b)','1.5',['I14']),('11','5',['G01']),('12','5',['T01','T03','T05']),('13(a)','2',['P03']),('13(b)','3',['P04']),('14(a)','3',['N01']),('14(b)','2',['B05'])],
}
# key -> (title, one-line answer)
K={
'U01':('What is UV-visible spectroscopy?',r'Study of absorption of 200--800 nm light; valence electrons jump to a higher orbital; the plot is absorbance against wavelength.'),
'U02':('Types of electronic transition; why the bands are broad',r'Energy order: $\sigma\to\sigma^*>n\to\sigma^*>\pi\to\pi^*>n\to\pi^*$. Acetone: all four. Ethanol: $\sigma\to\sigma^*$, $n\to\sigma^*$. Ethene: $\sigma\to\sigma^*$, $\pi\to\pi^*$. Bands are broad because many vibrational and rotational levels overlap.'),
'U03':('Transitions in acetone and the effect of solvent polarity',r'In UV-Vis: $\pi\to\pi^*$ (190 nm, strong) and $n\to\pi^*$ (about 280 nm, weak). A polar solvent moves $n\to\pi^*$ to shorter $\lambda$ (blue) and $\pi\to\pi^*$ to longer $\lambda$ (red).'),
'U04':('Chromophore and auxochrome',r'Chromophore: group that absorbs (C=C, C=O). Auxochrome: group with a lone pair (OH, \ce{NH2}) that shifts the chromophore to longer $\lambda$ and raises intensity. In \ce{CH2=CHCOCH3} the chromophores are C=C and C=O (conjugated).'),
'U05':('Benzene, toluene and phenol by UV',r'\lmax: benzene 255, toluene about 261, phenol about 270 nm. Toluene: hyperconjugation. Phenol: lone pair of OH joins the ring.'),
'U06':('Red shift and blue shift, with causes',r'Red (bathochromic): \lmax\ moves to longer $\lambda$ (conjugation, auxochrome, polar solvent for $\pi\to\pi^*$). Blue (hypsochromic): to shorter $\lambda$ (loss of conjugation, polar solvent for $n\to\pi^*$).'),
'U07':('1,3-pentadiene against 1,4-pentadiene',r'1,3-pentadiene (about 224 nm): its double bonds are conjugated, so the gap is smaller. 1,4-pentadiene absorbs below 200 nm.'),
'U08':('Acetone against methyl vinyl ketone',r'\ce{CH2=CHCOCH3}, because C=C is conjugated with C=O and the energy gap is smaller.'),
'U09':('Aniline: 230 nm in neutral, 203 nm in acid',r'In acid, aniline becomes \ce{C6H5NH3+}. The nitrogen lone pair is used up, conjugation with the ring is lost, and it absorbs like benzene (203 nm): a blue shift.'),
'U10':('Methylamine in neutral and acidic medium',r'Neutral: $n\to\sigma^*$ near 215 nm. Acid: \ce{CH3NH3+} has no lone pair, so this band disappears.'),
'U11':(r'\ce{CH3Cl}, \ce{CH3Br}, \ce{CH3I}: rising wavelength',r'The band is $n\to\sigma^*$. From Cl to I the lone pair is held less tightly, so the gap falls and \lmax\ rises.'),
'U12':('UV-visible spectrophotometer',r'Source $\to$ monochromator $\to$ sample and reference cells $\to$ detector $\to$ recorder.'),
'U13':('Beer--Lambert law, with derivation and limits',r'$A=\log(I_0/I)=\eps c l$. Valid for monochromatic light and dilute solutions (below about 0.01 M) with no association or dissociation.'),
'U14':('Absorbs 20\\% at 0.001 M: what concentration absorbs 80\\%?',r'$c_2=\mathbf{7.21\times10^{-3}}$ \textbf{M} (not 0.004 M).'),
'U15':('Path doubled, concentration halved',r'Absorbance does not change: $\eps\,(c/2)(2l)=\eps c l$.'),
'U16':(r'20\% transmittance, $4\times10^{-5}$ M, 2 cm',r'$A=0.699$; $\eps=\mathbf{8.74\times10^{3}}$ L\,mol$^{-1}$\,cm$^{-1}$.'),
'U17':(r'0.01 M transmits 20\% in 1.5 cm',r'$\eps=\mathbf{46.6}$ L\,mol$^{-1}$\,cm$^{-1}$.'),
'U18':(r'20\% transmittance, 2.5 cm, $\eps=12000$',r'$c=\mathbf{2.33\times10^{-5}}$ mol/L.'),
'U19':('Intensity falls to one fourth in 10 cm, 0.05 M',r'$\eps=\mathbf{1.20}$ L\,mol$^{-1}$\,cm$^{-1}$.'),
'U20':(r'Wavelength $2.80\times10^{-5}$ m: in cm, and its frequency',r'$2.80\times10^{-3}$ cm; $\nu=\mathbf{1.07\times10^{13}}$ Hz.'),
'U21':(r'Concentration in \textmu g/mL from $A=0.612$',r'$c=2.85\times10^{-5}$ M $=\mathbf{6.02}$ \textmu g/mL.'),
'U22':('Percentage transmittance from absorbance',r'(a) 31.6\,\%; (b) 10\,\%.'),
'U23':(r'25\% decrease in intensity, $\eps=245$ m$^2$/mol, 0.01 m',r'$c=\mathbf{0.051}$ mol/m$^3$ $=5.1\times10^{-5}$ mol/L.'),
'U24':('Yeast t-RNA: absorptivity and new absorbances',r'(a) 0.0209 L\,mol$^{-1}$\,cm$^{-1}$; (b) 0.1045; (c) 1.045.'),
'U25':('Camphor: concentration from absorbance',r'$c=\mathbf{0.018}$ mol/L.'),
'I01':('IR principle, conditions and selection rule',r'(1) The frequency of the radiation must equal the vibration frequency. (2) The dipole moment must change during the vibration. So HCl absorbs; \ce{H2} and \ce{Cl2} do not.'),
'I02':('Modes of vibration and how to count them',r'Stretching (symmetric, asymmetric) and bending (scissoring, rocking, wagging, twisting). Linear $3N-5$, non-linear $3N-6$. \ce{CO2} 4; \ce{H2O} 3; \ce{SO2} 3; \ce{CHCl3} 9.'),
'I03':('Factors that change the vibration frequency',r'$\bar\nu=\frac{1}{2\pi c}\sqrt{k/\mu}$: stronger bond, higher; heavier atoms, lower. Also hybridisation, resonance, inductive effect, hydrogen bonding, ring strain.'),
'I04':('Frequency and wavenumber of an O--H bond',r'$\nu=\mathbf{1.12\times10^{14}}$ Hz; $\bar\nu=\mathbf{3.72\times10^{3}}$ cm$^{-1}$.'),
'I05':('Why F--H stretches at a higher frequency than O--H',r'Fluorine is more electronegative, so the F--H bond is stronger (larger $k$); the reduced masses are almost equal.'),
'I06':(r'C=O order: \ce{HCHO}, \ce{CH3CHO}, \ce{CH3COCH3}',r'\ce{CH3COCH3} (1715) $<$ \ce{CH3CHO} (1730) $<$ \ce{HCHO} (1745 cm$^{-1}$): methyl groups push electrons and weaken C=O.'),
'I07':('Two lactones; ortho- and para-hydroxybenzoic acid',r'Saturated lactone about 1735--1750; conjugated lactone about 1720 cm$^{-1}$ plus a C=C band. ortho acid: intramolecular H-bond, C=O about 1660, O--H unchanged on dilution; para acid: intermolecular H-bond, C=O about 1680, O--H sharpens on dilution.'),
'I08':('Acid chloride against amide',r'Acid chloride (about 1800) $>$ amide (about 1650--1690 cm$^{-1}$): $-I$ effect of Cl raises, resonance of N lowers.'),
'I09':('Propanal against propanoic acid',r'Aldehyde: C--H pair at 2720 and 2820, C=O 1730. Acid: very broad O--H 2500--3300, C=O 1710 cm$^{-1}$.'),
'I10':('Acetone/acetic acid; primary/secondary amine; 2-hexyne/1-hexene',r'Only the acid has broad O--H 2500--3300. Primary amine: two N--H bands; secondary: one. 1-hexene: =C--H 3080 and C=C 1640; 2-hexyne: only a weak C$\equiv$C near 2200--2260 cm$^{-1}$.'),
'I11':(r'$\equiv$C--H stretch against alcohol O--H',r'Alkyne C--H at 3300 is sharp and is joined by C$\equiv$C near 2100; alcohol O--H (3200--3550 cm$^{-1}$) is broad and strong.'),
'I12':('Stretching frequency of DCl from HCl',r'$\bar\nu_{\text{DCl}}=2890\sqrt{\mu_{\text{HCl}}/\mu_{\text{DCl}}}=\mathbf{2072}$ cm$^{-1}$.'),
'I13':('2-propanol against propanone',r'2-propanol: broad O--H 3200--3550, no C=O. Propanone: sharp C=O 1715 cm$^{-1}$, no O--H.'),
'I14':('Force constant of CO from 2140 cm$^{-1}$',r'$\mu=1.138\times10^{-26}$ kg; $k=\mathbf{1.85\times10^{3}}$ N/m.'),
'I15':(r'Force constant of CO from $2.143\times10^{5}$ m$^{-1}$',r'$k=\mathbf{1.86\times10^{3}}$ N/m.'),
'I16':(r'Force constant of HCl from $8.667\times10^{13}$ s$^{-1}$',r'$k\approx\mathbf{479}$ N/m.'),
'I17':('Free O--H against hydrogen-bonded O--H',r'Hydrogen bonding weakens the O--H bond, so $k$ falls: free 3600--3650 (sharp), bonded 3200--3550 cm$^{-1}$ (broad).'),
'I18':('The fingerprint region',r'1500--400 cm$^{-1}$: a crowded pattern of bending and single-bond bands, unique to each molecule; used to confirm identity.'),
'N01':('Principle of NMR spectroscopy',r'Radio-frequency radiation flips spinning nuclei (\ce{^1H}) between two levels in a strong magnetic field when $h\nu=\Delta E$.'),
'N02':('Shielding and deshielding',r'Electrons around a proton oppose the field: shielded, upfield, small $\delta$. Electronegative neighbours remove electrons: deshielded, downfield, large $\delta$.'),
'N03':('TMS, the reference compound',r'\ce{(CH3)4Si}: 12 equivalent protons, one sharp signal, most shielded, so $\delta=0$; inert, volatile, soluble.'),
'N04':('Acetylenic protons upfield, aromatic protons downfield',r'The field of the circulating $\pi$ electrons opposes $B_0$ at the acetylenic H ($\delta$ 2--3) and adds to $B_0$ at the aromatic H ($\delta$ 7--8).'),
'N05':('Spin--spin coupling (splitting)',r'Neighbouring non-equivalent protons split a signal into $n+1$ peaks; the gap is the coupling constant $J$ (Hz).'),
'N06':('Signals in ethyl chloride, butanone and ethanol',r'\ce{CH3CH2Cl}: 2 signals (t, q). \ce{CH3COCH2CH3}: 3 (s, q, t). \ce{CH3CH2OH}: 3 (t, q, s).'),
'N07':('Signals in 2-bromobutane',r'4 signals: \ce{CH3} (d), CHBr (sextet), \ce{CH2} (quintet, really a multiplet), \ce{CH3} (t).'),
'N08':('Signals in 2-chloropropane and 1-butanol',r'2-chloropropane: 2 signals (doublet 6H, septet 1H). 1-butanol: 5 signals (t, sextet, quintet, t, s for OH).'),
'N09':('Relaxation processes',r'Spin--lattice ($T_1$): energy goes to the surroundings. Spin--spin ($T_2$): energy is exchanged between nuclei.'),
'C01':('What is corrosion; dry against wet',r'Slow destruction of a metal by chemical or electrochemical attack, because the metal returns to its stable ore-like form. Dry: direct attack by gas. Wet: anode and cathode in an electrolyte.'),
'C02':('Electrochemical corrosion in acidic medium',r'Anode: \ce{Fe -> Fe^2+ + 2e-}. Cathode: \ce{2H+ + 2e- -> H2 ^}. Overall: \ce{Fe + 2H+ -> Fe^2+ + H2 ^}.'),
'C03':('Electrochemical corrosion in neutral or alkaline medium',r'Anode: \ce{Fe -> Fe^2+ + 2e-}. Cathode: \ce{1/2 O2 + H2O + 2e- -> 2OH-}. Rust: \ce{Fe(OH)2 -> Fe(OH)3 -> Fe2O3.xH2O}.'),
'C04':('Dry (oxidation) corrosion and the nature of the oxide film',r'\ce{M -> M^{n+} + ne-}; oxygen becomes \ce{O^2-}; an oxide film forms. Stable: protects. Unstable: no corrosion. Volatile (\ce{MoO3}): fast, continuous corrosion. Porous: continues.'),
'C05':('Galvanic corrosion and its control',r'Two different metals in contact in an electrolyte: the more active one is the anode and corrodes. Use the same metal, insulate, or make the anode large.'),
'C06':('Iron with copper against iron with lead',r'The potential gap Fe--Cu (0.78 V) is larger than Fe--Pb (0.31 V), so the driving force is larger.'),
'C07':('Metals A and B joined in acid',r'A (above hydrogen) is the anode and dissolves; \ce{H2} is set free on B, which is protected.'),
'C08':('Differential aeration: the rod in water',r'The part with less oxygen (the bottom) becomes the anode and corrodes; the part near the water line is the cathode.'),
'C09':('Dust on an iron surface',r'Differential aeration (pitting): the covered spot has less oxygen, becomes the anode and corrodes.'),
'C10':('How anodic and cathodic areas form on one metal',r'Differences in composition, stress, oxygen supply or surface film give different potentials on the same surface.'),
'C11':('Pitting corrosion',r'Break in the protective film gives a small anode with a large cathode, so a deep pit forms. Control: smooth clean surface, no \ce{Cl-}, inhibitors, Mo-containing steel.'),
'C12':('Stress corrosion and caustic embrittlement',r'Stress plus a specific medium cracks the metal. In boilers \ce{Na2CO3 + H2O -> 2NaOH + CO2}; NaOH concentrates in cracks and dissolves stressed iron. Use phosphate, tannin or lignin.'),
'C13':('Intergranular corrosion',r'Attack along grain boundaries, where chromium is used up as carbide. Control: low carbon, add Ti or Nb, quench from 1050--1100\,\si{\celsius}.'),
'C14':('Passivation (passivity)',r'A thin, invisible, non-porous oxide film makes an active metal behave as noble (Al, Cr, stainless steel), so corrosion stops.'),
'C15':('Iron and aluminium above pH 10',r'Iron gets a protective hydroxide film. Aluminium is amphoteric: its film dissolves as \ce{[Al(OH)4]-}.'),
'C16':('Impure metal corrodes faster',r'Impurities and the metal form tiny galvanic cells; the metal is the anode.'),
'C17':('Factors that affect corrosion',r'Lower pH, lower overvoltage, small anode with large cathode, small stressed grains, high temperature and humidity all increase corrosion.'),
'C18':('Zinc coating against tin coating',r'Zn is anodic to iron and protects it even when broken. Sn is cathodic: at a pin hole, iron is a small anode and corrodes fast.'),
'C19':('Cathodic coating and its danger',r'Coating with a nobler metal (Sn, Cu, Ni) acts only as a barrier. If it breaks, the exposed iron corrodes faster.'),
'C20':('Corrosion inhibitors',r'Anodic (chromate, phosphate), cathodic (amines in acid; \ce{Na2SO3}, hydrazine, \ce{Zn} salts in neutral water), vapour-phase (dicyclohexylammonium nitrite).'),
'C21':('Cathodic protection by a sacrificial anode',r'A more active metal (Mg, Zn, Al) joined to iron corrodes instead. Condition: lower reduction potential than iron.'),
'C22':('Conditions for electrochemical corrosion',r'An anodic area, a cathodic area, an electrolyte, and an electrical contact between the two areas.'),
'C23':('Corrosion control by proper design',r'Avoid contact of different metals, crevices, sharp corners and stagnant water; make the anode large; allow drainage and cleaning.'),
'B01':('Primary cells and secondary cells',r'Primary: reaction not reversible, cannot be recharged (dry cell). Secondary: reversible, rechargeable (lead, Ni--Cd, Li-ion).'),
'B02':('Lead storage battery',r'\ce{Pb + PbO2 + 2H2SO4 <=> 2PbSO4 + 2H2O}; about 2 V per cell; six cells give 12 V.'),
'B03':('Lithium-ion battery; galvanic and electrolytic',r'\ce{Li+} moves graphite $\to$ \ce{LiCoO2} on discharge (galvanic) and back on charging (electrolytic); about 3.7 V.'),
'B04':('Nickel--cadmium battery',r'\ce{Cd + 2NiO(OH) + 2H2O <=> Cd(OH)2 + 2Ni(OH)2}; KOH electrolyte; about 1.2--1.4 V.'),
'B05':('Dry cell (Leclanch\\\'e cell)',r'Zn can anode, graphite rod in \ce{MnO2} cathode, \ce{NH4Cl}/\ce{ZnCl2} paste; 1.5 V; primary.'),
'B06':('Hydrogen--oxygen fuel cell',r'Anode: \ce{H2 + 2OH- -> 2H2O + 2e-}. Cathode: \ce{1/2 O2 + H2O + 2e- -> 2OH-}. Overall: \ce{H2 + 1/2 O2 -> H2O}, 1.23 V. Fuel is supplied from outside all the time.'),
'B07':('No salt bridge, no current',r'Without it, positive charge builds up at the anode side and negative charge at the cathode side; this stops electron flow.'),
'B08':(r'EMF of the Zn--Ag cell at 22.3\,\si{\celsius}',r'$E=\mathbf{1.49}$ V.'),
'B09':('Single vertical bar; Nernst equation',r'A single bar is a phase boundary. $E=E^\circ-\frac{0.0591}{n}\log Q$ at 25\,\si{\celsius}; gives EMF, pH, $K$ and solubility product.'),
'T01':('Thermogravimetric analysis (TGA)',r'Mass is recorded while the sample is heated at a fixed rate. Steps show loss of water, CO, \ce{CO2}. It sees only mass changes.'),
'T02':('Why TGA gives no information on phase change',r'Melting and crystal changes do not change the mass, so the TGA curve stays flat.'),
'T03':('Differential thermal analysis (DTA)',r'$\Delta T$ between sample and inert reference (\ce{Al2O3}) is recorded. Endothermic: sample cooler, downward peak. Exothermic: upward peak.'),
'T04':('TGA against DTA; how they complement each other',r'TGA: mass, only changes with mass loss. DTA: $\Delta T$, all heat changes. Together they tell melting from decomposition.'),
'T05':('DSC and how it differs from DTA',r'DSC measures the heat flow needed to keep sample and reference at the same temperature; peak area gives $\Delta H$. DTA measures $\Delta T$ only.'),
'A01':('Atomic force microscope (AFM)',r'A sharp tip on a cantilever feels atomic forces; a laser and photodiode measure the bending; feedback keeps it constant and gives a 3D map.'),
'A02':('AFM against SEM',r'AFM: tip, true 3D height, any sample, air or liquid. SEM: electron beam, 2D-looking image, vacuum, conducting sample.'),
'A03':('Scanning electron microscope (SEM)',r'A focused electron beam scans the surface; secondary electrons form the image. A non-conductor charges up, so it is coated with gold.'),
'P01':('Gibbs phase rule and its terms',r'$F=C-P+2$, where $P$ = phases, $C$ = components, $F$ = degrees of freedom.'),
'P02':('Phase diagram of water',r'Areas $F=2$; curves OA, OB, OC $F=1$; triple point (0.0098\,\si{\celsius}, 4.58 mm Hg) $F=0$. OC slopes to the left.'),
'P03':(r'Count $P$, $C$, $F$: \ce{CaCO3} and ice--water--vapour',r'(i) $P=3$, $C=2$, $F=1$. (ii) $P=3$, $C=1$, $F=0$.'),
'P04':('Two-component eutectic system (Pb--Ag)',r'$F=C-P+1$. Curves AO, BO $F=1$; liquid area $F=2$; eutectic (303\,\si{\celsius}, 2.6\,\% Ag) $F=0$.'),
'X01':('Classification of nanomaterials',r'By dimensions outside the nanoscale: 0D (quantum dots), 1D (nanotubes), 2D (graphene), 3D (nanocomposites).'),
'X02':('Nanotechnology; surface area to volume ratio',r'For a sphere $S/V=3/r$: the ratio rises as the size falls, so nanoparticles are more reactive.'),
'X03':('2D nanomaterials and graphene',r'One atom thick sheet of $sp^2$ carbon. Very strong and highly conducting; used in touch screens, batteries, sensors, composites.'),
'X04':('Carbon nanotubes: types, synthesis, properties',r'Rolled graphene. Arc discharge, laser ablation or chemical vapour deposition (mainly MWNT). Very strong; conducts electricity and heat.'),
'X05':('Fullerenes',r'\ce{C60}: 12 pentagons and 20 hexagons. Made by arc discharge between graphite rods in helium, then toluene extraction.'),
'X06':('Nanomaterials, backbone of technology',r'Fullerenes (drug delivery), nanotubes (composites, sensors), graphene (screens, batteries).'),
'X07':('Intrinsic, n-type and p-type semiconductors',r'n-type: Group 15 impurity (P, As) gives extra electrons. p-type: Group 13 impurity (B, Al) gives holes.'),
'X08':('Solar energy and the solar cell',r'Light makes electron--hole pairs in a p--n junction; the junction field separates them and drives a current.'),
'X09':('Role of semiconductors in solar cells and photocatalysis',r'Light above the band gap makes electron--hole pairs. Solar cell: a junction turns them into current. Photocatalysis: they drive redox reactions.'),
'X10':(r'\ce{TiO2} photocatalysis',r'UV light ($\lambda<388$ nm) makes $e^-$ and $h^+$; these form \ce{^{.}O2-} and \ce{^{.}OH}, which break down pollutants to \ce{CO2} and \ce{H2O}.'),
'X11':('Conducting polymers and doping',r'Conjugated polymers (polyacetylene, polyaniline). p-doping (oxidise with \ce{I2}) or n-doping (reduce with Na) raises conductivity by many powers of ten.'),
'X12':('Composite materials',r'Matrix (binds, transfers load) + reinforcement (gives strength) + interface. Example: glass fibre in polyester.'),
'X13':('Cement: raw materials and manufacture',r'Limestone, clay, iron oxide, gypsum. Mix, burn in a rotary kiln up to 1400--1500\,\si{\celsius}, cool the clinker, grind with 2--3\,\% gypsum.'),
'G01':('Green chemistry and its twelve principles',r'Design that reduces or removes hazardous substances. Twelve principles; explain atom economy, safer solvents, catalysis, renewable feedstock.'),
'G02':('Biofuel and the synthesis of biodiesel',r'Triglyceride + \ce{3CH3OH} (NaOH catalyst) $\to$ 3 methyl esters (biodiesel) + glycerol.'),
'G03':('Alternative sources of energy',r'Solar, wind, hydro, biomass, geothermal, tidal, hydrogen: renewable and low in pollution.'),
'W01':(r'Lime and soda for 30,000 L of water',r'Lime $=\mathbf{2.413}$ \textbf{kg}; soda $=\mathbf{2.434}$ \textbf{kg}.'),
'W02':(r'Lime and soda for 50,000 L of water',r'Lime $=4.59$ kg (4.86 kg if the aluminate is ignored); soda $=4.00$ kg.'),
'W03':('BOD: meaning, difference from COD, and the 840/230 ppm sum',r'BOD: oxygen used by microbes in 5 days at 20\,\si{\celsius}. COD: oxygen for complete chemical oxidation; COD $>$ BOD. Sum: $(840-230)\times\frac{80}{50}=\mathbf{976}$ ppm.'),
'W04':('COD from the dichromate volume',r'COD $=\mathbf{15.9}$ mg/L.'),
'W05':(r'Temporary, permanent and total hardness',r'Temporary 7.53, permanent 4.67, total $\mathbf{12.2}$ mg/L as \ce{CaCO3}.'),
'W05b':(r'Degree of hardness; 168 mg/L \ce{MgCO3}',r'$168\times100/84=\mathbf{200}$ mg/L \ce{CaCO3} equivalent (200 ppm).'),
'W06':('Softening of water; lime--soda process',r'Removing \ce{Ca^2+} and \ce{Mg^2+}. Lime removes temporary hardness and Mg; soda removes permanent Ca hardness; the solids are filtered.'),
'W06z':('Zeolite process',r'\ce{Na2Ze + Ca^2+ -> CaZe + 2Na+}; regenerated with 10\,\% NaCl.'),
'W07':('Domestic water: specifications and disinfection',r'Clear, pH 6.5--8.5, TDS below 500 ppm, no harmful germs. Disinfect by boiling, bleaching powder, chlorine, chloramine, ozone, UV.'),
'W07c':('Coagulation',r'Alum gives \ce{Al(OH)3} flocs that neutralise and trap fine charged particles, which then settle.'),
'W08':('Waste water treatment; activated sludge',r'Preliminary, primary (settling), secondary (aerobic microbes), tertiary. Activated sludge: aerate sewage with returned sludge.'),
'W09':('Smog: London and photochemical',r'London: smoke + \ce{SO2} + fog, cold, reducing. Photochemical: \ce{NO_x} + hydrocarbons + sunlight, oxidising. Primary: NO, hydrocarbons. Secondary: \ce{O3}, PAN, aldehydes.'),
'W10':('Thick-film, thin-film lubrication',r'Thick (hydrodynamic): film above 1000 \AA, surfaces never touch, light load and high speed. Thin (boundary): adsorbed layer, heavy load and slow speed.'),
'W11':('Antioxidants and detergents in oils',r'Antioxidants (phenols, amines) stop oxidation. Detergents keep carbon and sludge suspended so that parts stay clean.'),
'W12':('Flash point high, cloud point low',r'Flash point above working temperature: no fire. Cloud point below it: no wax, so the oil still flows.'),
'W12b':('Aniline point; Sligh oxidation number',r'Aniline point: lowest temperature at which equal volumes of oil and aniline mix; high value means few aromatics. Sligh number: precipitate formed when oil is oxidised; low is good.'),
'W12v':('Viscosity and viscosity index',r'Viscosity: resistance to flow. Index 90: viscosity changes little with temperature, close to the best standard oil (100).'),
'W13':('Greases classified by soap',r'Calcium (up to 80), sodium (up to 175), lithium (up to about 150), aluminium (up to 90\,\si{\celsius}), axle greases.'),
'W14':('Greenhouse effect, carbon credit, EIA',r'Greenhouse gases trap infrared; one carbon credit = right to emit 1 tonne \ce{CO2}; EIA studies the effects of a project before approval.'),
}
UNIT=lambda k:{'U':'UV','I':'IR','N':'NMR','C':'Corrosion','B':'Cells','T':'Thermal','A':'Microscopy','P':'Phase rule','X':'Materials','G':'Green','W':'Old syllabus'}[k[0]]
# theory boxes that also go into the Concepts Book as full-marks answers
CON='U01 U02 U03 U04 U06 U09 U12 U13 I01 I02 I03 I05 I06 I07 I08 I13 I14 I17 I18 N01 N02 N03 N04 N05 N06 N09 B01 B02 B03 B04 B05 B06 B07 B08 B09 C01 C02 C03 C04 C05 C08 C11 C12 C13 C14 C17 C18 C20 C21 C22 C23 T01 T03 T04 T05 A01 A02 A03 P01 P02 P03 P04 X01 X02 X03 X04 X05 X07 X08 X10 X11 X12 X13 G01 G02 G03'.split()
app={k:[] for k in K}
for p,qs in Q.items():
    for n,m,ks in qs:
        for k in ks: app[k].append((p,n,m))
def esc(s): return s
if __name__=='__main__':
    miss=[k for k in K if not app[k]]; assert not miss,miss
    for p,q in Q.items():
        tot=sum(float(m) for _,m,_ in q); print(p,P[p][2],len(q),'rows',tot,'marks')
    os.makedirs(G,exist_ok=True)
    with open(G+'/incl.tex','w') as f:
        for k in K:
            mids=[a for a in app[k] if P[a[0]][2]=='mid']; ends=[a for a in app[k] if P[a[0]][2]=='end']
            if mids: f.write(f'\\csdef{{inc@mid@{k}}}{{}}')
            if ends: f.write(f'\\csdef{{inc@end@{k}}}{{}}')
            if k in CON: f.write(f'\\csdef{{inc@con@{k}}}{{}}')
            t=', '.join(f'{P[p][1]} Q{n}' for p,n,m in app[k])
            f.write(f'\\csdef{{tags@{k}}}{{{t}}}\n')
            f.write(f'\\csdef{{title@{k}}}{{{K[k][0]}}}\n')
    for typ in('mid','end'):
        # answer keys, newest first
        with open(f'{G}/key_{typ}.tex','w') as f:
            for p in reversed([p for p in P if P[p][2]==typ]):
                f.write('\\subsection{'+P[p][0]+'}\n{\\small\\color{gray!70!black}'+P[p][3]+('. Question 4: any two of three. Question 5: any two of three. That is why the marks below add up to more than 50.' if p=='E3' else '. All questions compulsory.')+'}\\par\n')
                f.write('\\begin{keytable}\n')
                for n,m,ks in Q[p]:
                    for i,k in enumerate(ks):
                        a=f'{n}' if i==0 else ''; b=m if i==0 else ''
                        f.write(f'{a} & {b} & \\textbf{{{K[k][0]}{'' if K[k][0][-1] in '?.' else '.'}}} {K[k][1]} & \\Sref{{{k}}}\\\\\n')
                    f.write('\\keysep\n')
                f.write('\\end{keytable}\n')
        # reuse table
        rows=[]
        for k in K:
            a=[x for x in app[k] if P[x[0]][2]==typ]
            ps=list(dict.fromkeys(x[0] for x in a))
            if len(ps)>=2: rows.append((len(ps),k,ps))
        rows.sort(key=lambda r:(-r[0],-max(list(P).index(x) for x in r[2])))
        npap=len([p for p in P if P[p][2]==typ])
        with open(f'{G}/reuse_{typ}.tex','w') as f:
            for n,k,ps in rows:
                if typ=='end' and k[0]=='W': continue
                f.write(f'{K[k][0]} & {n} & {", ".join(P[p][1].split(" ",1)[1] for p in ps)} & \\Sref{{{k}}}\\\\\n')
        print(typ,'papers',npap,'reused',len(rows)); print([(r[1],r[0]) for r in rows])
        # topic matrix
        ps=[p for p in P if P[p][2]==typ]
        if typ=='end': ps=ps[-6:]
        units=['UV','IR','NMR','Cells','Corrosion','Thermal','Microscopy','Phase rule','Materials','Green','Old syllabus']
        name={'UV':'UV-visible spectroscopy','IR':'IR spectroscopy','NMR':'NMR spectroscopy','Cells':'Cells, batteries, fuel cells','Thermal':'Thermal analysis (TGA, DTA, DSC)','Microscopy':'AFM and SEM','Materials':'Engineering materials','Green':'Green chemistry, biofuel, energy','Old syllabus':'Water, lubricants, pollution (old syllabus)'}
        with open(f'{G}/matrix_{typ}.tex','w') as f:
            f.write('\\begin{tabular}{@{}l'+'c'*len(ps)+'@{}}\\toprule\n\\textbf{Marks per unit} & '+' & '.join('\\rotatebox{70}{\\footnotesize '+P[p][1].split(' ',1)[1]+'}' for p in ps)+'\\\\\\midrule\n')
            for u in units:
                r=[]
                for p in ps:
                    s=0
                    for n,m,ks in Q[p]: s+=float(m)*sum(UNIT(k)==u for k in ks)/len(ks)
                    r.append('--' if s==0 else f'{s:.1f}'.replace('.0',''))
                if any(x!='--' for x in r): f.write(name.get(u,u)+' & '+' & '.join(r)+'\\\\\n'); print(u,r)
            f.write('\\bottomrule\\end{tabular}\n')
    print(len(K),'keys', 'mid',sum(any(P[a[0]][2]=='mid' for a in app[k]) for k in K),'end',sum(any(P[a[0]][2]=='end' for a in app[k]) for k in K))
    print('question rows mid',sum(len(Q[p]) for p in Q if P[p][2]=='mid'),'end',sum(len(Q[p]) for p in Q if P[p][2]=='end'))

# keep the last row of every table with its closing rule
import re
for n in ('key_mid','key_end','reuse_mid','reuse_end'):
    q=os.path.join(G,n+'.tex'); t=open(q).read()
    t=t.replace('\\\\\n\\keysep\n\\end{keytable}','\\\\*\n\\bottomrule\n\\end{keytable}')
    if n.startswith('reuse'): t=re.sub(r'\\\\\s*$',lambda m:'\\\\*\n\\bottomrule\n',t)
    open(q,'w').write(t)
