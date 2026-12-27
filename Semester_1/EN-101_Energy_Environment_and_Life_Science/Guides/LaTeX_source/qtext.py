# exact wording of the questions as printed in the papers
import re
Q={
'L7':'What is respiration? Differentiate between aerobic and anaerobic respiration.',
'L10':'Describe the methods of enhancing food production through biotechnology or traditional practices. (May 2025. The December 2023 paper: Briefly describe various methods involved in strategies for enhancement in food production.)',
'L5':'What is the importance of species biodiversity? Write causes of biodiversity loss and differentiate between in-situ and ex-situ conservation. (December 2025. The mid-sem paper: Explain the ecological significance of biodiversity and compare in-situ and ex-situ conservation strategies.)',
'I1':'Discuss the major sources of air pollution and their impact on human health and the environment. Support your answer with relevant examples. (May 2025. December 2024 asks for causes and control methods; the mid-sem paper asks for sources, effects, control and two control devices.)',
'I2':'What are the effects of water pollution, and what measures can be implemented to control and mitigate its impact on the environment?',
'I3':'Define solid waste and explain its major sources. Discuss the environmental and health effects of improper solid waste disposal, and suggest suitable control measures. (December 2025. May 2025 asks for sources, types and disposal methods; the mid-sem paper asks for two scientific methods.)',
'I4':'Stubble burning is often blamed for severe pollution episodes in Delhi-NCR. Critically analyse the reasons why farmers continue this practice and suggest practical, sustainable alternatives.',
'I5':'What are the effects of agrochemicals on soil and water quality, biodiversity, and human health? (December 2024. May 2025: How do agrochemicals affect soil and water quality? Suggest sustainable alternatives.)',
'I6':'Explain how agro-chemicals and radioactive wastes affect the environment and human health. Suggest measures to reduce their harmful impacts. (The mid-sem paper also asks for the major sources.)',
'I7':'Discuss how enhanced greenhouse effect leads to global warming. Mention the major greenhouse gases and their sources.',
'I8':"Explain the causes and impacts of the greenhouse effect and ozone depletion on the Earth's environment. (May 2026. December 2023: How are the Greenhouse Effect, Global Warming, and Ozone Depletion connected to environmental issues, and why are they important to address?)",
'I9':'What is a carbon footprint, and how does it influence global climate change? What steps can individuals and organizations take to reduce their carbon footprints?',
'I10':'What is meant by carbon footprint and carbon trading? Explain how both concepts are connected and how they contribute to climate change mitigation at individual and global levels. (May 2025. The other two papers ask nearly the same; May 2026 says ``carbon credits\'\'.)',
'I11':'List four national and four international agencies responsible for environmental protection. Briefly describe their roles.',
'I12':'What is carbon capture? Explain different methods of carbon capture.',
'E1':'What are the various renewable energy conversion methods? Explain the working of each method with neat, labelled diagrams. (Mid-sem February 2026. The end-sem papers ask for working principles and applications; December 2025 adds how they reduce carbon emissions.)',
'E2':'Describe the different conventional energy sources used for power generation, transportation, and heat production. Discuss their advantages and disadvantages.',
'E3':'Explain why conventional energy sources are considered non-renewable and discuss their future limitations.',
'E4':'Compare conventional and renewable energy sources with respect to availability, environmental impacts, and sustainability. Give suitable examples of each. (The end-sem paper asks for the comparison in power generation, transportation, and heat production.)',
'E5':"What are some technological advancements in India's efforts for renewable energy, and which institutions are involved in supporting these programs?",
'E6':'What is sustainability and how can it be applied in everyday life? What are Sustainable Development Goals (SDGs) and why are they important?',
'E7':'Explain the concept of sustainability in relation to energy and environmental protection. Discuss the role of technological advances and renewable-energy programmes in India in achieving sustainable development.',
'E8':'Discuss the role of Indian environmental policies in addressing climate change. (December 2025. December 2023: Discuss the role of energy and environment policies in mitigating climate change.)',
'E9':'Explain the role of environmental policies and movements in environmental protection and conservation, giving two suitable examples of each.',
}
for g in 'LPIE':
    f=f'bulk/{g}.tex'; s=open(f).read()
    for k,v in Q.items():
        if k[0]!=g: continue
        s,n=re.subn(r'(\\begin\{sq\}\{%s\}\{[^\n]*?\}\{[^\n]*?\}\{)(?=[A-Z])[^\n]*\}\n\\asked'%k,lambda m:m[1]+v+'}\n\\asked',s); assert n==1,k
    open(f,'w').write(s)
