"""
Builds data/facts.json from the FACTS list below.

Each entry is a fact manually extracted from one of the four source reports
(see sources.json) and structured to match schema.json. Run this script
whenever facts are added or edited; it validates every entry against the
schema before writing the output, so a typo'd category or missing field
fails fast instead of silently corrupting facts.json.

Usage:
    python3 build_facts.py
"""

import json
import re
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SCHEMA_PATH = BASE_DIR / "schema.json"
SOURCES_PATH = BASE_DIR / "sources.json"
OUTPUT_PATH = BASE_DIR / "facts.json"

ID_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def fact(id, source_id, category, metric, finding,
         value=None, unit=None, period=None, region=None, industry=None,
         segment_type=None, segment_name=None, section=None, quote=None, tags=None):
    return {
        "id": id,
        "source_id": source_id,
        "category": category,
        "metric": metric,
        "value": value,
        "unit": unit,
        "period": period,
        "region": region,
        "industry": industry,
        "segment_type": segment_type,
        "segment_name": segment_name,
        "finding": finding,
        "section": section,
        "quote": quote,
        "tags": tags or [],
    }


GVR = "grandview_cv_market"
MORDOR = "mordor_cv_market"
MCK = "mckinsey_state_of_ai_2025"
STAN = "stanford_ai_index_2025_ch4"

FACTS = [
    # ---------------------------------------------------------------
    # Grand View Research — Computer Vision Market
    # ---------------------------------------------------------------
    fact("gvr-market-size-2024", GVR, "market_size",
         "Global computer vision market size",
         "The global computer vision market size was estimated at USD 19.82 billion in 2024.",
         value=19.82, unit="USD billion", period="2024", region="Global",
         section="Market Size & Forecast",
         quote="The global computer vision market size was estimated at USD 19.82 billion in 2024 "
               "and is expected to reach USD 23.62 billion in 2025."),
    fact("gvr-market-size-2025", GVR, "market_size",
         "Global computer vision market size estimate",
         "The global computer vision market is expected to reach USD 23.62 billion in 2025.",
         value=23.62, unit="USD billion", period="2025", region="Global",
         section="Market Size & Forecast",
         quote="The global computer vision market size was estimated at USD 19.82 billion in 2024 "
               "and is expected to reach USD 23.62 billion in 2025."),
    fact("gvr-market-forecast-2030", GVR, "growth_forecast",
         "Global computer vision market forecast",
         "The global computer vision market is projected to reach USD 58.29 billion by 2030.",
         value=58.29, unit="USD billion", period="2030", region="Global",
         section="Market Size & Forecast",
         quote="The global computer vision market is expected to grow at a compound annual growth "
               "rate of 19.8% from 2025 to 2030 to reach USD 58.29 billion by 2030."),
    fact("gvr-cagr-2025-2030", GVR, "growth_forecast",
         "Global computer vision market CAGR",
         "The global computer vision market is projected to grow at a CAGR of 19.8% from 2025 to 2030.",
         value=19.8, unit="percent CAGR", period="2025-2030", region="Global",
         section="Market Size & Forecast",
         quote="The global computer vision market size was estimated at USD 19.82 billion in 2024 "
               "and is projected to reach USD 58.29 billion by 2030, growing at a CAGR of 19.8% "
               "from 2025 to 2030."),
    fact("gvr-component-hardware-share-2024", GVR, "market_segment_share",
         "Hardware share of computer vision revenue",
         "The hardware segment led the computer vision market in 2024, accounting for over 71% of global revenue.",
         value=71, unit="percent", period="2024", region="Global",
         segment_type="component", segment_name="Hardware", section="Component Insights",
         quote="The hardware segment led the market in 2024, accounting for over 71% share of the "
               "global revenue."),
    fact("gvr-component-software-growth", GVR, "growth_forecast",
         "Software segment growth outlook",
         "The software segment is predicted to see the fastest growth of any component segment in the coming years.",
         period="2025-2030", region="Global",
         segment_type="component", segment_name="Software", section="Component Insights",
         quote="The software segment is predicted to foresee the fastest growth in the coming years."),
    fact("gvr-product-smart-camera-2024", GVR, "market_segment_share",
         "Smart camera-based systems dominate product segment",
         "The smart camera-based computer vision system segment dominated the product category in 2024, due to cost-effectiveness and simple integration.",
         period="2024", region="Global",
         segment_type="product", segment_name="Smart Camera-Based", section="Product Insights",
         quote="The smart camera-based computer vision system segment dominated the market in 2024."),
    fact("gvr-product-pc-based-growth", GVR, "growth_forecast",
         "PC-based systems growth outlook",
         "The PC-based computer vision systems segment is predicted to see significant growth in the coming years.",
         period="2025-2030", region="Global",
         segment_type="product", segment_name="PC-Based", section="Product Insights",
         quote="The PC-based computer vision systems segment is predicted to foresee significant "
               "growth in the coming years."),
    fact("gvr-vertical-non-industrial-2024", GVR, "market_segment_share",
         "Non-industrial vertical dominance",
         "The non-industrial segment (security & surveillance, agriculture, healthcare, consumer electronics, retail, autonomous vehicles, etc.) dominated the market in 2024.",
         period="2024", region="Global",
         segment_type="vertical", segment_name="Non-Industrial", section="Vertical Insights",
         quote="The non-industrial segment dominated the market in 2024."),
    fact("gvr-vertical-industrial-growth", GVR, "growth_forecast",
         "Industrial vertical growth outlook",
         "The industrial segment (automotive, pharmaceuticals, electronics & semiconductor, food & packaging, machinery) is anticipated to witness significant growth in the coming years.",
         period="2025-2030", region="Global",
         segment_type="vertical", segment_name="Industrial", section="Vertical Insights",
         quote="The industrial segment is anticipated to witness significant growth in the coming years."),
    fact("gvr-application-qa-inspection-2024", GVR, "market_segment_share",
         "Quality assurance & inspection leads applications",
         "The quality assurance & inspection segment dominated the computer vision market by application in 2024.",
         period="2024", region="Global",
         segment_type="application", segment_name="Quality Assurance & Inspection", section="Application Insights",
         quote="The quality assurance & inspection segment dominated the market in 2024."),
    fact("gvr-application-3d-visualization-growth", GVR, "growth_forecast",
         "3D visualization & interactive 3D modeling growth outlook",
         "The 3D visualization & interactive 3D modeling application segment is anticipated to exhibit a significant CAGR over the forecast period, driven by VR/AR demand and Building Information Modeling.",
         period="2025-2030", region="Global",
         segment_type="application", segment_name="3D Visualization & Interactive 3D Modeling",
         section="Application Insights",
         quote="The 3D visualization & interactive 3D modeling segment is anticipated to exhibit a "
               "significant CAGR over the forecast period."),
    fact("gvr-region-apac-share-2024", GVR, "regional_share",
         "Asia Pacific revenue share",
         "Asia Pacific dominated the computer vision market with a revenue share of over 41.7% in 2024, attributed to rapid industrialization, automation, and a strong electronics/semiconductor and automotive sector presence.",
         value=41.7, unit="percent", period="2024", region="Asia Pacific",
         section="Regional Insights",
         quote="The Asia Pacific dominated the computer vision market with a share of 41.7% in 2024. "
               "This is attributable to the significantly increasing investments in Chinese companies "
               "for computer vision technology."),
    fact("gvr-region-north-america-growth", GVR, "growth_forecast",
         "North America growth outlook",
         "The North America computer vision market is anticipated to register a significant CAGR over the forecast period, driven by AI/deep learning adoption, autonomous vehicles, and healthcare growth.",
         period="2025-2030", region="North America",
         section="Regional Insights",
         quote="The North America computer vision market region is anticipated to register a "
               "significant CAGR over the forecast period. Rising adoption of AI and Deep Learning, "
               "expanding applications in autonomous vehicles, and growth in the healthcare industry "
               "are driving the growth of the North America market."),
    fact("gvr-region-us-dominant-2024", GVR, "regional_share",
         "US dominant within North America",
         "The computer vision market in the U.S. held a dominant position within North America in 2024, driven by heavy government and military investment in security, surveillance, and defense applications.",
         period="2024", region="United States",
         section="U.S. Computer Vision Market Trends",
         quote="The computer vision market in the U.S. held a dominant position in 2024. The U.S. "
               "government and military are investing heavily in computer vision for security, "
               "surveillance, and defense applications, including drone technology and border "
               "surveillance systems."),
    fact("gvr-key-finding-drivers", GVR, "key_finding",
         "Primary market growth drivers",
         "Increased demand for automation across industries, growth of AI/ML technologies, advancements in hardware and imaging sensors, and rising demand for autonomous vehicles are the primary drivers of computer vision market growth.",
         period="2024-2030", region="Global", section="Computer Vision Market Summary",
         quote="Various factors, such as increased demand for automation across industries, growth "
               "of AI and Machine Learning (ML) technologies, advancements in hardware and imaging "
               "sensors, and rising demand for autonomous vehicles, are the primary driving factors "
               "of the market growth."),
    fact("gvr-key-finding-players", GVR, "key_finding",
         "Key market players",
         "Leading companies in the computer vision market include Amazon Web Services, Basler AG, Cognex Corporation, Google, Intel Corporation, Microsoft, NVIDIA Corporation, Omron Corporation, Qualcomm Technologies, and Teledyne Vision Solutions.",
         region="Global", section="Key Computer Vision Company Insights",
         quote="Some key players operating in the computer vision market include Amazon Web Services, "
               "Inc.; Basler AG; Cognex Corporation; Google; Intel Corporation; Microsoft; NVIDIA "
               "Corporation; Omron Corporation; Qualcomm Technologies, Inc.; and Teledyne Vision "
               "Solutions.",
         tags=["companies", "competitive-landscape"]),
    fact("gvr-report-scope", GVR, "key_finding",
         "Report scope and segmentation",
         "The report segments the global computer vision market by component (hardware, software), product (smart camera-based, PC-based), application, vertical, and region, covering historical data 2017-2023 and forecasts 2025-2030.",
         region="Global", section="Computer Vision Market Report Scope",
         quote="This report forecasts revenue growth at global, regional, and country levels and "
               "provides an analysis of the latest industry trends in each of the sub-segments from "
               "2017 to 2030. For this study, Grand View Research has segmented the global computer "
               "vision market report based on component, product, application, vertical, and region.",
         tags=["methodology"]),

    # ---------------------------------------------------------------
    # Mordor Intelligence — Computer Vision Market
    # ---------------------------------------------------------------
    fact("mordor-market-size-2025", MORDOR, "market_size",
         "Global computer vision market size",
         "The computer vision market size is projected to be USD 27.39 billion in 2025.",
         value=27.39, unit="USD billion", period="2025", region="Global",
         section="Computer Vision Market Analysis by Mordor Intelligence",
         quote="The computer vision market size is projected to be USD 27.39 billion in 2025, USD "
               "32.88 billion in 2026, and reach USD 68.38 billion by 2031, growing at a CAGR of "
               "15.77% from 2026 to 2031."),
    fact("mordor-market-size-2026", MORDOR, "market_size",
         "Global computer vision market size",
         "The computer vision market size is projected to be USD 32.88 billion in 2026.",
         value=32.88, unit="USD billion", period="2026", region="Global",
         section="Market Overview",
         quote="The computer vision market size is projected to be USD 27.39 billion in 2025, USD "
               "32.88 billion in 2026, and reach USD 68.38 billion by 2031, growing at a CAGR of "
               "15.77% from 2026 to 2031."),
    fact("mordor-market-forecast-2031", MORDOR, "growth_forecast",
         "Global computer vision market forecast",
         "The computer vision market is forecast to reach USD 68.38 billion by 2031.",
         value=68.38, unit="USD billion", period="2031", region="Global",
         section="Market Overview",
         quote="It is forecast to reach USD 68.38 billion by 2031, expanding at a 15.77% CAGR from "
               "2026 to 2031."),
    fact("mordor-cagr-2026-2031", MORDOR, "growth_forecast",
         "Global computer vision market CAGR",
         "The computer vision market is forecast to grow at a 15.77% CAGR from 2026 to 2031.",
         value=15.77, unit="percent CAGR", period="2026-2031", region="Global",
         section="Market Overview",
         quote="It is forecast to reach USD 68.38 billion by 2031, expanding at a 15.77% CAGR from "
               "2026 to 2031."),
    fact("mordor-component-hardware-share-2025", MORDOR, "market_segment_share",
         "Hardware share of computer vision revenue",
         "Hardware accounted for 65.21% of the computer vision market share in 2025.",
         value=65.21, unit="percent", period="2025", region="Global",
         segment_type="component", segment_name="Hardware", section="Key Report Takeaways",
         quote="By components, hardware accounted for 65.21% of the computer vision market share in "
               "2025, whereas software is advancing at a 15.87% CAGR through 2031."),
    fact("mordor-component-software-cagr", MORDOR, "growth_forecast",
         "Software segment CAGR",
         "Software is advancing at a 15.87% CAGR through 2031 as enterprises shift from perpetual licenses to subscription-based deep-learning platforms.",
         value=15.87, unit="percent CAGR", period="2025-2031", region="Global",
         segment_type="component", segment_name="Software", section="Segment Analysis: By Components",
         quote="OpenCV 4.9, TensorFlow Lite 2.15, and commercial middleware from AWS Panorama and "
               "Azure IoT Edge simplify deployment, spurring a 15.87% CAGR for software through 2031."),
    fact("mordor-industry-manufacturing-share-2025", MORDOR, "industry_adoption",
         "Manufacturing share of computer vision market",
         "Manufacturing led the computer vision market by end-user industry with 28.49% of the market size in 2025.",
         value=28.49, unit="percent", period="2025", industry="Manufacturing",
         section="Segment Analysis: By End-User Industry",
         quote="By end-user industry, manufacturing led with 28.49% of the computer vision market "
               "size in 2025, but automotive is the fastest-growing segment at an 18.23% CAGR over "
               "2026-2031."),
    fact("mordor-industry-automotive-cagr", MORDOR, "growth_forecast",
         "Automotive segment CAGR",
         "Automotive is the fastest-growing end-user industry for computer vision, projected at an 18.23% CAGR over 2026-2031 as camera counts per vehicle continue to climb.",
         value=18.23, unit="percent CAGR", period="2026-2031", industry="Automotive",
         section="Segment Analysis: By End-User Industry",
         quote="Automotive, however, is charting the highest growth at an 18.23% CAGR because camera "
               "counts per vehicle continue to climb."),
    fact("mordor-industry-life-sciences-share-2025", MORDOR, "industry_adoption",
         "Life sciences share of computer vision market",
         "Life sciences held 12% of the computer vision market in 2025 after drug makers upgraded vial inspection to meet revised EU GMP Annex 1 rules.",
         value=12, unit="percent", period="2025", industry="Life Sciences",
         section="Segment Analysis: By End-User Industry",
         quote="Life sciences held 12% after drug makers upgraded vial inspection to meet revised "
               "Annex 1 rules, while defense and security reached 8% on the back of Teledyne FLIR "
               "sales."),
    fact("mordor-industry-defense-share-2025", MORDOR, "industry_adoption",
         "Defense and security share of computer vision market",
         "Defense and security reached 8% of the computer vision market in 2025, on the back of Teledyne FLIR sales.",
         value=8, unit="percent", period="2025", industry="Defense and Security",
         section="Segment Analysis: By End-User Industry",
         quote="Life sciences held 12% after drug makers upgraded vial inspection to meet revised "
               "Annex 1 rules, while defense and security reached 8% on the back of Teledyne FLIR "
               "sales."),
    fact("mordor-application-inspection-share-2025", MORDOR, "market_segment_share",
         "Inspection & quality assurance share of applications",
         "Inspection and quality assurance delivered 41.08% of computer vision revenue by application in 2025.",
         value=41.08, unit="percent", period="2025", region="Global",
         segment_type="application", segment_name="Inspection and Quality Assurance",
         section="Segment Analysis: By Application",
         quote="By application, inspection and quality assurance commanded 41.08% revenue in 2025; "
               "3D modeling and reconstruction is expanding at a 17.42% CAGR through 2031."),
    fact("mordor-application-measurement-share-2025", MORDOR, "market_segment_share",
         "Measurement & metrology share of applications",
         "Measurement and metrology followed inspection with 18% of 2025 application revenue, using laser-triangulation systems holding +-5-micron tolerances.",
         value=18, unit="percent", period="2025", region="Global",
         segment_type="application", segment_name="Measurement and Metrology",
         section="Segment Analysis: By Application",
         quote="Measurement and metrology followed at 18% with laser-triangulation systems that hold "
               "±5-micron tolerances for machined parts, vital to ISO 9001 compliance."),
    fact("mordor-application-3d-modeling-cagr", MORDOR, "growth_forecast",
         "3D modeling & reconstruction CAGR",
         "3D modeling and reconstruction is the fastest-growing application, charting a 17.42% CAGR through 2031 as LiDAR-camera fusion enables site-scale point clouds.",
         value=17.42, unit="percent CAGR", period="2025-2031", region="Global",
         segment_type="application", segment_name="3D Modeling and Reconstruction",
         section="Segment Analysis: By Application",
         quote="3D modeling and reconstruction is the application to watch, charting a 17.42% CAGR "
               "because LiDAR-camera fusion now delivers site-scale point clouds for construction, "
               "mining, and augmented-reality retail."),
    fact("mordor-deployment-edge-share-2025", MORDOR, "deployment_type",
         "Edge deployment share",
         "Edge configurations secured 47.33% of computer vision revenue in 2025, growing at a 17.29% CAGR, the fastest of any deployment type, driven by latency and data-sovereignty requirements.",
         value=47.33, unit="percent", period="2025", region="Global",
         segment_type="deployment", segment_name="Edge", section="Segment Analysis: By Deployment",
         quote="By deployment, edge solutions held 47.33% share in 2025 and are growing at a 17.29% "
               "CAGR, outpacing both cloud and on-premise alternatives."),
    fact("mordor-deployment-onpremise-share-2025", MORDOR, "deployment_type",
         "On-premise deployment share",
         "On-premise installations held 32% of computer vision revenue in 2025, remaining preferred in defense and pharma for air-gapped-network compliance (ITAR, 21 CFR).",
         value=32, unit="percent", period="2025", region="Global",
         segment_type="deployment", segment_name="On-Premise", section="Segment Analysis: By Deployment",
         quote="On-premise installations, at 32%, remain preferred in defense and pharma because "
               "air-gapped networks ease compliance with ITAR and 21 CFR rules."),
    fact("mordor-deployment-cloud-share-2025", MORDOR, "deployment_type",
         "Cloud deployment share",
         "Cloud platforms held 21% of computer vision revenue in 2025, down from prior years, though they remain indispensable for training large vision transformers.",
         value=21, unit="percent", period="2025", region="Global",
         segment_type="deployment", segment_name="Cloud", section="Segment Analysis: By Deployment",
         quote="Cloud platforms held 21% share, down from prior years, yet they stay indispensable "
               "for training large vision transformers."),
    fact("mordor-region-north-america-share-2025", MORDOR, "regional_share",
         "North America revenue share",
         "North America held 49.01% of computer vision market revenue in 2025, the largest of any region, buoyed by USD 52 billion in CHIPS Act incentives.",
         value=49.01, unit="percent", period="2025", region="North America",
         section="Geography Analysis",
         quote="North America held 49.01% of 2025 revenue, buoyed by USD 52 billion in CHIPS Act "
               "incentives that expanded domestic fab capacity for vision processors."),
    fact("mordor-region-apac-cagr", MORDOR, "growth_forecast",
         "Asia-Pacific growth outlook",
         "Asia-Pacific is the fastest-growing region for computer vision, projected at a 16.39% CAGR between 2026 and 2031, driven by Chinese industrial policy and India's Production-Linked Incentive scheme.",
         value=16.39, unit="percent CAGR", period="2026-2031", region="Asia-Pacific",
         section="Geography Analysis",
         quote="Asia-Pacific is the fastest-growing region, projected at a 16.39% CAGR. China alone "
               "generated 22% of global 2025 revenue, but U.S. export controls on high-end GPUs are "
               "motivating a shift toward Huawei Ascend processors."),
    fact("mordor-region-china-share-2025", MORDOR, "regional_share",
         "China share of global computer vision revenue",
         "China alone generated 22% of global computer vision revenue in 2025.",
         value=22, unit="percent", period="2025", region="China",
         section="Geography Analysis",
         quote="China alone generated 22% of global 2025 revenue, but U.S. export controls on "
               "high-end GPUs are motivating a shift toward Huawei Ascend processors."),
    fact("mordor-region-europe-share-2025", MORDOR, "regional_share",
         "Europe revenue share",
         "Europe captured 18% of computer vision market share in 2025.",
         value=18, unit="percent", period="2025", region="Europe",
         section="Geography Analysis",
         quote="Europe captured 18% share in 2025. Germany disbursed EUR 500 million for Industrie "
               "4.0 upgrades, yet EU AI Act conformity assessments costing about EUR 300,000 per "
               "system slow smaller plants."),
    fact("mordor-competitive-top5-share-2025", MORDOR, "key_finding",
         "Top-5 vendor concentration",
         "In 2025, the top five players in the computer vision market (Intel, NVIDIA, Cognex, Keyence, and Sony) collectively accounted for around 38% of market revenue.",
         value=38, unit="percent", period="2025", region="Global",
         section="Competitive Landscape",
         quote="In 2025, the top five players in the computer vision market - Intel, NVIDIA, Cognex, "
               "Keyence, and Sony - collectively accounted for around 38% of the market's revenue.",
         tags=["companies", "competitive-landscape"]),
    fact("mordor-adas-camera-shipments", MORDOR, "key_finding",
         "ADAS camera shipment growth",
         "Global ADAS camera shipments are expected to reach 240 million units in 2026, up from 200 million in 2025, driven by mandatory forward-collision warning rules taking effect in 2026.",
         value=240, unit="million units", period="2026", region="Global",
         industry="Automotive", section="Surge in Automotive ADAS Camera Integration",
         quote="Combined with Chinese and European safety mandates that make forward-collision "
               "warning compulsory by 2026, global ADAS camera shipments are expected to reach 240 "
               "million in 2026, up from 200 million in 2025."),
    fact("mordor-vision-robots-share-2025", MORDOR, "industry_adoption",
         "Vision-equipped robots share of installations",
         "The International Federation of Robotics reported that vision-equipped robots comprised 38% of 2025 robot installations, up from 29% in 2023.",
         value=38, unit="percent", period="2025", industry="Manufacturing",
         section="Rising Adoption of Vision-Guided Robotics in Manufacturing",
         quote="The International Federation of Robotics reported that vision-equipped robots "
               "comprised 38% of 2025 installations, up from 29% in 2023.",
         tags=["robotics"]),
    fact("mordor-engineer-shortage", MORDOR, "labor_market",
         "Computer vision engineer talent shortage",
         "Demand for skilled computer-vision engineers outstripped supply by 3.2 to 1 in North America in 2025, elevating median U.S. salaries to USD 165,000.",
         value=165000, unit="USD median annual salary", period="2025", region="North America",
         section="Shortage of Skilled Computer-Vision Engineers",
         quote="LinkedIn's 2025 Workforce Report shows demand outstripping supply by 3.2 to 1 in "
               "North America, elevating median U.S. salaries to USD 165,000."),
    fact("mordor-market-concentration", MORDOR, "key_finding",
         "Market concentration",
         "Mordor Intelligence rates overall market concentration in the computer vision industry as Medium.",
         period="2025", region="Global", section="Market Overview",
         quote="Market Concentration: Medium."),

    # ---------------------------------------------------------------
    # McKinsey — The State of AI (March 2025)
    # ---------------------------------------------------------------
    fact("mck-ai-use-2024", MCK, "industry_adoption",
         "Organizations using AI in at least one function",
         "78% of respondents say their organizations use AI in at least one business function in 2024, up from 72% in early 2024 and 55% a year earlier.",
         value=78, unit="percent", period="2024", region="Global",
         section="AI use continues to climb",
         quote="In the latest survey, 78 percent of respondents say their organizations use AI in "
               "at least one business function, up from 72 percent in early 2024 and 55 percent a "
               "year earlier."),
    fact("mck-genai-use-2024", MCK, "industry_adoption",
         "Organizations regularly using generative AI",
         "71% of respondents say their organizations regularly use generative AI in at least one business function, up from 65% in early 2024.",
         value=71, unit="percent", period="2024", region="Global",
         section="AI use continues to climb",
         quote="The use of gen AI has seen a similar jump since early 2024: 71 percent of "
               "respondents say their organizations regularly use gen AI in at least one business "
               "function, up from 65 percent in early 2024.",
         tags=["generative-ai"]),
    fact("mck-avg-functions-using-ai", MCK, "industry_adoption",
         "Average number of business functions using AI",
         "Organizations report using AI in an average of three business functions, up from prior surveys but still a minority of the eleven functions surveyed.",
         value=3, unit="count of functions", period="2024", region="Global",
         section="AI use continues to climb",
         quote="Responses show organizations using AI in an average of three business "
               "functions—an increase from early 2024, but still a minority of functions."),
    fact("mck-genai-use-technology-2024", MCK, "industry_adoption",
         "Generative AI use in technology sector",
         "88% of technology-sector respondents say their organizations use generative AI in at least one business function, the highest of any industry surveyed.",
         value=88, unit="percent", period="2024", industry="Technology",
         section="Deployment of AI Capabilities",
         quote="Exhibit 10, \"Using gen AI in at least 1 function\": Technology 88%.",
         tags=["generative-ai"]),
    fact("mck-genai-use-professional-services-2024", MCK, "industry_adoption",
         "Generative AI use in professional services",
         "80% of respondents in business, legal, and professional services say their organizations use generative AI in at least one business function.",
         value=80, unit="percent", period="2024", industry="Business, Legal, and Professional Services",
         section="Deployment of AI Capabilities",
         quote="Exhibit 10, \"Using gen AI in at least 1 function\": business, legal, and "
               "professional services 80%.",
         tags=["generative-ai"]),
    fact("mck-genai-use-financial-services-2024", MCK, "industry_adoption",
         "Generative AI use in financial services",
         "68% of financial-services respondents say their organizations use generative AI in at least one business function.",
         value=68, unit="percent", period="2024", industry="Financial Services",
         section="Deployment of AI Capabilities",
         quote="Exhibit 10, \"Using gen AI in at least 1 function\": financial services 68%.",
         tags=["generative-ai"]),
    fact("mck-genai-marketing-sales-overall-2024", MCK, "market_segment_share",
         "Generative AI use in marketing and sales",
         "42% of respondents overall say their organizations are regularly using generative AI in marketing and sales, the most common function across industries.",
         value=42, unit="percent", period="2024", region="Global",
         segment_type="business_function", segment_name="Marketing and Sales",
         section="Deployment of AI Capabilities",
         quote="Organizations across industries have begun to use gen AI in marketing and sales, "
               "though other uses vary by industry. (Exhibit 10, \"Marketing and sales\" — "
               "Overall: 42%.)",
         tags=["generative-ai"]),
    fact("mck-ceo-governance-oversight", MCK, "key_finding",
         "CEO oversight of AI governance",
         "28% of respondents whose organizations use AI report that their CEO is responsible for overseeing AI governance; 17% say it is overseen by the board of directors.",
         value=28, unit="percent", period="2024", region="Global",
         section="How companies are organizing their gen AI deployment",
         quote="Twenty-eight percent of respondents whose organizations use AI report that their "
               "CEO is responsible for overseeing AI governance, though the share is smaller at "
               "larger organizations with $500 million or more in annual revenues, and 17 percent "
               "say AI governance is overseen by their board of directors."),
    fact("mck-workflow-redesign", MCK, "key_finding",
         "Fundamental workflow redesign due to gen AI",
         "21% of respondents reporting gen AI use say their organizations have fundamentally redesigned at least some workflows as a result.",
         value=21, unit="percent", period="2024", region="Global",
         section="How companies are organizing their gen AI deployment",
         quote="Twenty-one percent of respondents reporting gen AI use by their organizations say "
               "their organizations have fundamentally redesigned at least some workflows."),
    fact("mck-genai-output-review-full", MCK, "key_finding",
         "Full review of generative AI outputs",
         "27% of respondents whose organizations use gen AI say employees review all content created by gen AI before it is used.",
         value=27, unit="percent", period="2024", region="Global",
         section="Organizations vary widely in how they monitor gen AI outputs",
         quote="Twenty-seven percent of respondents whose organizations use gen AI say that "
               "employees review all content created by gen AI before it is used—for example, "
               "before a customer sees a chatbot's response or before an AI-generated image is "
               "used in marketing materials."),
    fact("mck-negative-consequences", MCK, "key_finding",
         "Organizations experiencing negative gen AI consequences",
         "47% of respondents say their organizations have experienced at least one negative consequence from gen AI use, compared with 44% in early 2024.",
         value=47, unit="percent", period="2024", region="Global",
         section="Organizations are addressing more gen-AI-related risks",
         quote="The findings show little change since early 2024 in the share of respondents "
               "reporting negative consequences from gen AI use. Forty-seven percent say their "
               "organizations have experienced at least one consequence, compared with 44 percent "
               "in early 2024."),
    fact("mck-genai-risk-mitigation-top3", MCK, "key_finding",
         "Most commonly mitigated gen AI risks",
         "Organizations are increasingly likely to say they are actively managing risks related to inaccuracy, cybersecurity, and intellectual property infringement — the three gen-AI-related risks most commonly reported to have caused negative consequences.",
         period="2023-2024", region="Global",
         section="Organizations are addressing more gen-AI-related risks",
         quote="Respondents are more likely than in early 2024 to say their organizations are "
               "actively managing risks related to inaccuracy, cybersecurity, and intellectual "
               "property infringement (Exhibit 3)—three of the gen-AI-related risks that "
               "respondents most commonly say have caused negative consequences for their "
               "organizations.",
         tags=["risk-mitigation", "generative-ai"]),
    fact("mck-genai-risk-categories-tracked", MCK, "key_finding",
         "Taxonomy of gen AI risks organizations track",
         "McKinsey's survey tracks organizational mitigation efforts across 13 categories of gen-AI-related risk: inaccuracy, cybersecurity, intellectual property infringement, regulatory compliance, personal/individual privacy, explainability, workforce/labor displacement, equity and fairness, organizational reputation, national security, physical safety, environmental impact, and political stability.",
         period="2023-2024", region="Global",
         section="Organizations are addressing more gen-AI-related risks",
         quote="Gen-AI-related risks that organizations are working to mitigate: Inaccuracy, "
               "Cybersecurity, Intellectual property infringement, Regulatory compliance, "
               "Personal/individual privacy, Explainability, Workforce/labor displacement, Equity "
               "and fairness, Organizational reputation, National security, Physical safety, "
               "Environmental impact, Political stability, None of the above.",
         tags=["risk-mitigation", "generative-ai"]),
    fact("mck-larger-orgs-risk-mitigation", MCK, "key_finding",
         "Risk mitigation gap by company size",
         "Respondents at larger organizations report mitigating more gen-AI-related risks than respondents at other organizations, particularly cybersecurity and privacy risks, but are no more likely to address risks relating to the accuracy or explainability of AI outputs.",
         period="2024", region="Global",
         section="Organizations are addressing more gen-AI-related risks",
         quote="Respondents at larger organizations report mitigating more risks than respondents "
               "from other organizations do. They are much more likely than others to say their "
               "organizations are managing potential cybersecurity and privacy risks, for example, "
               "but they are not any more likely to be addressing risks relating to the accuracy "
               "or explainability of AI outputs.",
         tags=["risk-mitigation", "generative-ai"]),
    fact("mck-human-in-the-loop", MCK, "key_finding",
         "Human-in-the-loop mechanisms for validating gen AI outputs",
         "Companies that report capturing value from gen AI are rewiring their business processes to embed gen AI solutions while incorporating human-in-the-loop mechanisms to validate models and outputs and mitigate associated risks.",
         period="2024", region="Global",
         section="Best practices for adoption and scaling can enable value > McKinsey commentary (Bryce Hall)",
         quote="In addition, companies that report capturing value from gen AI are \"rewiring\" "
               "their business processes to effectively embed gen AI solutions while appropriately "
               "incorporating human-in-the-loop mechanisms to validate models and outputs and "
               "effectively mitigating risks associated with the technology.",
         tags=["human-in-the-loop", "governance", "generative-ai"]),
    fact("mck-adoption-best-practices", MCK, "key_finding",
         "Adoption of gen AI scaling best practices",
         "Fewer than one-third of respondents report their organizations are following most of 12 gen AI adoption and scaling best practices, and fewer than one in five are tracking well-defined KPIs.",
         period="2024", region="Global",
         section="Best practices for adoption and scaling",
         quote="So far, less than one-third of respondents report that their organizations are "
               "following most of the 12 adoption and scaling practices, with less than one in "
               "five saying their organizations are tracking KPIs for gen AI solutions."),
    fact("mck-hired-ai-compliance-specialists", MCK, "labor_market",
         "Hiring of AI compliance specialists",
         "13% of respondents say their organizations have hired AI compliance specialists in the past 12 months.",
         value=13, unit="percent", period="2024", region="Global",
         section="AI is shifting the skills that organizations need",
         quote="Thirteen percent of respondents say their organizations have hired AI compliance "
               "specialists, and 6 percent report hiring AI ethics specialists."),
    fact("mck-hired-ai-ethics-specialists", MCK, "labor_market",
         "Hiring of AI ethics specialists",
         "6% of respondents say their organizations have hired AI ethics specialists in the past 12 months.",
         value=6, unit="percent", period="2024", region="Global",
         section="AI is shifting the skills that organizations need",
         quote="Thirteen percent of respondents say their organizations have hired AI compliance "
               "specialists, and 6 percent report hiring AI ethics specialists."),
    fact("mck-data-scientist-demand", MCK, "labor_market",
         "Expected demand for data scientists",
         "Half of respondents whose organizations use AI say their employers will need more AI data scientists over the next year.",
         value=50, unit="percent", period="2025", region="Global",
         section="AI is shifting the skills that organizations need",
         quote="One exception is AI data scientists, who will continue to be in high demand in the "
               "year ahead: Half of respondents whose organizations use AI say their employers will "
               "need more data scientists than they have now."),
    fact("mck-workforce-little-change", MCK, "workforce_impact",
         "Expected workforce size impact of gen AI",
         "38% of respondents whose organizations use AI predict gen AI will have little effect on the size of their organization's workforce over the next three years.",
         value=38, unit="percent", period="2024-2027", region="Global",
         section="AI is shifting the skills that organizations need",
         quote="Overall, though, a plurality of respondents (38 percent) whose organizations use AI "
               "predict that use of gen AI will have little effect on the size of their "
               "organization's workforce in the next three years."),
    fact("mck-region-north-america-ai-use-2024", MCK, "industry_adoption",
         "AI use in North America",
         "82% of North America respondents report their organizations use AI in at least one business function in 2024, up from 61% in 2023, leading all regions.",
         value=82, unit="percent", period="2024", region="North America",
         section="Deployment of AI Capabilities",
         quote="North America remains the leader in use of AI (82%), but only by a small margin."),
    fact("mck-region-greater-china-ai-use-growth", MCK, "industry_adoption",
         "AI use growth in Greater China",
         "AI use by organizations in Greater China (incl. Hong Kong, Taiwan, Macau) grew 27 percentage points year-over-year, to 75% in 2024, one of the largest regional gains.",
         value=75, unit="percent", period="2024", region="Greater China",
         section="Deployment of AI Capabilities",
         quote="One of the most significant year-over-year growth rates was seen in Greater China, "
               "where organizations' reported use grew by 27 percentage points."),
    fact("mck-region-europe-ai-use-2024", MCK, "industry_adoption",
         "AI use in Europe",
         "80% of Europe respondents report their organizations use AI in at least one business function in 2024, up 23 percentage points from 57% in 2023.",
         value=80, unit="percent", period="2024", region="Europe",
         section="Deployment of AI Capabilities",
         quote="Europe also experienced a significant increase in AI usage rates, growing by 23 "
               "percentage points to 80% since 2023."),
    fact("mck-cost-savings-service-operations", MCK, "key_finding",
         "Cost savings from AI in service operations",
         "49% of respondents whose organizations use AI in service operations report cost savings, the function most likely to report savings, though most report savings below 10%.",
         value=49, unit="percent", period="2024", region="Global",
         segment_type="business_function", segment_name="Service Operations",
         section="Industry Usage",
         quote="The areas where respondents most frequently reported that their use of AI has "
               "resulted in cost savings were service operations (49%), followed by supply chain "
               "management (43%) and software engineering (41%), but most of them report cost "
               "savings of less than 10%."),
    fact("mck-revenue-gains-marketing-sales", MCK, "key_finding",
         "Revenue gains from AI in marketing and sales",
         "71% of respondents using AI in marketing and sales report revenue gains, the highest of any function, though the most common increase is less than 5%.",
         value=71, unit="percent", period="2024", region="Global",
         segment_type="business_function", segment_name="Marketing and Sales",
         section="Industry Usage",
         quote="With regard to revenue, 71% of respondents using AI in marketing and sales report "
               "revenue gains, 63% in supply chain management, and 57% in service operations, but "
               "the most common level of revenue increases is less than 5%."),
    fact("mck-ebit-impact-limited", MCK, "key_finding",
         "Enterprise-level EBIT impact of gen AI",
         "More than 80% of respondents say their organizations are not seeing a tangible impact on enterprise-level EBIT from gen AI use; 17% say 5% or more of EBIT is attributable to gen AI.",
         value=80, unit="percent", period="2024", region="Global",
         section="Cost decrease and revenue increase from generative AI use",
         quote="More than 80 percent of respondents say their organizations aren't seeing a "
               "tangible impact on enterprise-level EBIT from their use of gen AI. Seventeen "
               "percent of respondents say 5 percent or more of their organization's EBIT in the "
               "past 12 months is attributable to the use of gen AI."),
    fact("mck-clevel-genai-personal-use", MCK, "labor_market",
         "C-level personal use of gen AI",
         "53% of surveyed C-level executives say they are regularly using gen AI at work, compared with 44% of midlevel managers.",
         value=53, unit="percent", period="2024", region="Global",
         section="C-level executives are using gen AI more than others",
         quote="Fifty-three percent of surveyed executives say they are regularly using gen AI at "
               "work, compared with 44 percent of midlevel managers."),
    fact("mck-genai-content-text", MCK, "key_finding",
         "Most common generative AI content type",
         "63% of respondents using gen AI say their organizations generate text outputs, the most common modality, followed by images (36%) and computer code (27%).",
         value=63, unit="percent", period="2024", region="Global",
         section="Organizations vary widely in how they monitor gen AI outputs",
         quote="Most respondents reporting use of gen AI—63 percent—say that their organizations "
               "are using gen AI to create text outputs, but organizations are also experimenting "
               "with other modalities. More than one-third of respondents say their organizations "
               "are generating images, and more than one-quarter use it to create computer code.",
         tags=["generative-ai"]),
    fact("mck-survey-methodology", MCK, "key_finding",
         "Survey methodology",
         "The McKinsey Global Survey on AI was fielded online from July 16-31, 2024, garnering 1,491 responses from 101 nations; 42% of respondents work for organizations with $500 million or more in annual revenue.",
         period="2024", region="Global", section="About the research",
         quote="The online survey was in the field from July 16 to July 31, 2024, and garnered "
               "responses from 1,491 participants in 101 nations representing the full range of "
               "regions, industries, company sizes, functional specialties, and tenures. "
               "Forty-two percent of respondents say they work for organizations with more than "
               "$500 million in annual revenues.",
         tags=["methodology"]),

    # ---------------------------------------------------------------
    # Stanford AI Index 2025 — Chapter 4: Economy
    # ---------------------------------------------------------------
    fact("stan-total-investment-2024", STAN, "investment",
         "Global corporate AI investment",
         "Total global corporate AI investment reached $252.3 billion in 2024, an increase of 25.5% from 2023.",
         value=252.3, unit="USD billion", period="2024", region="Global",
         section="4.3 Investment > Corporate Investment",
         quote="In 2024, the total investment grew to $252.3 billion, an increase of 25.5% from "
               "2023."),
    fact("stan-private-investment-2024", STAN, "investment",
         "Global private AI investment",
         "Global private AI investment climbed 44.5% in 2024, the first year-over-year growth since 2021.",
         value=44.5, unit="percent YoY growth", period="2024", region="Global",
         section="4.3 Investment > Startup Activity",
         quote="Global private AI investment increased 44.5% between 2023 and 2024, marking the "
               "first year-over-year growth since 2021."),
    fact("stan-investment-decade-growth", STAN, "key_finding",
         "Decade-long AI investment growth",
         "Total corporate AI investment has grown more than thirteenfold since 2014.",
         period="2014-2024", region="Global", section="Chapter Highlights",
         quote="The sector has experienced dramatic expansion over the past decade, with total "
               "investment growing more than thirteenfold since 2014."),
    fact("stan-genai-investment-2024", STAN, "investment",
         "Generative AI private investment",
         "Private investment in generative AI reached $33.9 billion in 2024, up 18.7% from 2023 and over 8.5 times 2022 levels, representing more than 20% of all AI-related private investment.",
         value=33.9, unit="USD billion", period="2024", region="Global",
         segment_type="focus_area", segment_name="Generative AI",
         section="4.3 Investment > Startup Activity",
         quote="Private investment in generative AI reached $33.9 billion in 2024, up 18.7% from "
               "2023 and over 8.5 times higher than 2022 levels. The sector now represents more "
               "than 20% of all AI-related private investment.",
         tags=["generative-ai"]),
    fact("stan-us-investment-2024", STAN, "investment",
         "US private AI investment",
         "US private AI investment hit $109.1 billion in 2024, nearly 12 times higher than China's $9.3 billion and 24 times the UK's $4.5 billion.",
         value=109.1, unit="USD billion", period="2024", region="United States",
         section="4.3 Investment > Regional Comparison by Funding Amount",
         quote="U.S. private AI investment hit $109.1 billion in 2024, nearly 12 times higher than "
               "China's $9.3 billion and 24 times the U.K.'s $4.5 billion."),
    fact("stan-china-investment-2024", STAN, "investment",
         "China private AI investment",
         "China's private AI investment reached $9.3 billion in 2024.",
         value=9.29, unit="USD billion", period="2024", region="China",
         section="4.3 Investment > Regional Comparison by Funding Amount",
         quote="U.S. private AI investment hit $109.1 billion in 2024, nearly 12 times higher than "
               "China's $9.3 billion and 24 times the U.K.'s $4.5 billion."),
    fact("stan-uk-investment-2024", STAN, "investment",
         "UK private AI investment",
         "The United Kingdom's private AI investment reached $4.5 billion in 2024.",
         value=4.52, unit="USD billion", period="2024", region="United Kingdom",
         section="4.3 Investment > Regional Comparison by Funding Amount",
         quote="U.S. private AI investment hit $109.1 billion in 2024, nearly 12 times higher than "
               "China's $9.3 billion and 24 times the U.K.'s $4.5 billion."),
    fact("stan-us-cumulative-investment", STAN, "investment",
         "Cumulative US private AI investment (2013-2024)",
         "Cumulative US private AI investment since 2013 totals $470.9 billion, more than 3.9x China's cumulative $119.3 billion.",
         value=470.92, unit="USD billion", period="2013-2024", region="United States",
         section="4.3 Investment > Regional Comparison by Funding Amount",
         quote="When aggregating private AI investments since 2013, the country rankings remain the "
               "same: The United States leads with $470.9 billion invested, followed by China with "
               "$119.3 billion, and the United Kingdom with $28.2 billion."),
    fact("stan-newly-funded-companies-2024", STAN, "investment",
         "Newly funded AI companies worldwide",
         "The number of newly funded AI companies worldwide jumped to 2,049 in 2024, an 8.4% increase over 2023.",
         value=2049, unit="count", period="2024", region="Global",
         section="4.3 Investment > Startup Activity",
         quote="The number of newly funded AI companies in 2024 jumped to 2,049, an 8.4% increase "
               "over the previous year."),
    fact("stan-newly-funded-genai-companies-2024", STAN, "investment",
         "Newly funded generative AI companies",
         "214 new generative AI startups received funding in 2024, compared to 179 in 2023 and just 31 in 2019.",
         value=214, unit="count", period="2024", region="Global",
         segment_type="focus_area", segment_name="Generative AI",
         section="4.3 Investment > Startup Activity",
         quote="In addition, 2024 registered an increase in the number of newly funded generative "
               "AI companies, with 214 new startups receiving funding, compared to 179 in 2023, and "
               "31 in 2019.",
         tags=["generative-ai"]),
    fact("stan-us-newly-funded-companies-2024", STAN, "investment",
         "Newly funded AI companies in the US",
         "The United States led with 1,073 newly funded AI companies in 2024, followed by the United Kingdom (116) and China (98).",
         value=1073, unit="count", period="2024", region="United States",
         section="4.3 Investment > Regional Comparison by Newly Funded AI Companies",
         quote="Consistent with trends in private investment, the United States leads all regions "
               "with 1,073 new AI companies, followed by the United Kingdom with 116, and China "
               "with 98."),
    fact("stan-avg-investment-event-size-2024", STAN, "investment",
         "Average AI private investment event size",
         "The average size of AI private investment events grew from $31.6 million in 2023 to $45.4 million in 2024.",
         value=45.43, unit="USD million", period="2024", region="Global",
         section="4.3 Investment > Startup Activity",
         quote="From 2023 to 2024, the average increased significantly, growing from $31.6 million "
               "to $45.4 million."),
    fact("stan-billion-dollar-rounds-2024", STAN, "investment",
         "Funding rounds exceeding $1 billion",
         "There were 15 AI private investment events exceeding $1 billion in 2024, up from 9 in 2023.",
         value=15, unit="count", period="2024", region="Global",
         section="4.3 Investment > Startup Activity",
         quote="In 2024, there were 15 AI private investment events that involved funding sizes "
               "greater than $1 billion."),
    fact("stan-focus-area-infrastructure-2024", STAN, "investment",
         "Top AI investment focus area",
         "AI infrastructure/research/governance attracted the most private AI investment of any focus area in 2024, at $37.3 billion.",
         value=37.27, unit="USD billion", period="2024", region="Global",
         segment_type="focus_area", segment_name="AI Infrastructure/Research/Governance",
         section="4.3 Investment > Focus Area Analysis",
         quote="The focus areas that attracted the most investment in 2024 were AI "
               "infrastructure/research/governance ($37.3 billion); data management and processing "
               "($16.6 billion); and medical and healthcare ($11 billion)."),
    fact("stan-focus-area-data-management-2024", STAN, "investment",
         "Data management/processing investment",
         "Data management and processing was the second-largest AI investment focus area in 2024, at $16.6 billion.",
         value=16.59, unit="USD billion", period="2024", region="Global",
         segment_type="focus_area", segment_name="Data Management, Processing",
         section="4.3 Investment > Focus Area Analysis",
         quote="The focus areas that attracted the most investment in 2024 were AI "
               "infrastructure/research/governance ($37.3 billion); data management and processing "
               "($16.6 billion); and medical and healthcare ($11 billion)."),
    fact("stan-focus-area-medical-2024", STAN, "investment",
         "Medical and healthcare AI investment",
         "Medical and healthcare was a leading AI investment focus area in 2024, attracting $11.0 billion.",
         value=11.0, unit="USD billion", period="2024", region="Global", industry="Healthcare",
         segment_type="focus_area", segment_name="Medical and Health Care",
         section="4.3 Investment > Focus Area Analysis",
         quote="The focus areas that attracted the most investment in 2024 were AI "
               "infrastructure/research/governance ($37.3 billion); data management and processing "
               "($16.6 billion); and medical and healthcare ($11 billion)."),
    fact("stan-ai-use-2024", STAN, "industry_adoption",
         "Organizational AI use (citing McKinsey)",
         "The proportion of survey respondents reporting AI use by their organizations jumped to 78% in 2024 from 55% in 2023.",
         value=78, unit="percent", period="2024", region="Global",
         section="4.4 Corporate Activity > Use of AI Capabilities",
         quote="In 2024, the proportion of survey respondents reporting AI use by their "
               "organizations jumped to 78% from 55% in 2023."),
    fact("stan-genai-use-2024", STAN, "industry_adoption",
         "Organizational generative AI use (citing McKinsey)",
         "The share of respondents using generative AI in at least one business function more than doubled, from 33% in 2023 to 71% in 2024.",
         value=71, unit="percent", period="2024", region="Global",
         section="4.4 Corporate Activity > Use of AI Capabilities",
         quote="Similarly, the number of respondents who reported using generative AI in at least "
               "one business function more than doubled—from 33% in 2023 to 71% last year.",
         tags=["generative-ai"]),
    fact("stan-industry-usage-tech-it-2024", STAN, "industry_adoption",
         "IT function AI usage in technology sector",
         "AI usage was greatest in the IT function within the technology industry, at 48% in 2024, the single highest industry-function combination measured.",
         value=48, unit="percent", period="2024", industry="Technology",
         segment_type="business_function", segment_name="IT",
         section="4.4 Corporate Activity > Use of AI Capabilities",
         quote="Figure 4.4.2 shows AI usage by industry and AI function in 2024. The greatest usage "
               "was in IT for tech (48%), followed by product and/or service development for tech "
               "(47%) and marketing and sales for tech (47%)."),
    fact("stan-genai-top-use-case", STAN, "key_finding",
         "Most common generative AI use case",
         "Marketing strategy content support is the most common generative AI use case, reported by 27% of respondents, followed by knowledge management (19%) and personalization (19%).",
         value=27, unit="percent", period="2024", region="Global",
         section="4.4 Corporate Activity > Deployment of Generative AI Capabilities",
         quote="The most common application is marketing strategy content support (27%), followed "
               "by knowledge management (19%), personalization (19%), and design development (14%).",
         tags=["generative-ai"]),
    fact("stan-productivity-gain-range", STAN, "productivity",
         "AI productivity gain range across studies",
         "Five major academic studies covering over 200,000 professionals found consistent AI-driven productivity gains ranging from 10% to 45%, with particularly strong effects in technical, customer support, and creative tasks.",
         value=None, unit="percent range (10-45)", period="2023-2024", region="Global",
         section="4.4 Corporate Activity > AI's Labor Impact",
         quote="The research, encompassing over 200,000 professionals across multiple industries "
               "and contexts, reveals consistent productivity gains ranging from 10% to 45%, with "
               "particularly strong effects in technical, customer support, and creative tasks."),
    fact("stan-customer-support-productivity", STAN, "productivity",
         "Customer support productivity gain",
         "A study of 5,179 customer support agents found AI adoption increased the number of issues resolved per hour by 14.2%.",
         value=14.2, unit="percent", period="2023", region="Global",
         industry="Customer Support", section="4.4 Corporate Activity > Productivity Trends",
         quote="Analyzing data from 5,179 customer support agents, the study examined the staggered "
               "introduction of a generative AI-powered conversational assistant. The researchers "
               "found that AI adoption increased the number of issues resolved per hour by 14.2%."),
    fact("stan-software-productivity-junior", STAN, "productivity",
         "Junior developer productivity gain",
         "In software development, junior developers experienced productivity increases of 21-40% from AI assistance, compared to 7-16% for senior developers, illustrating AI's equalizing effect.",
         value=None, unit="percent range (21-40)", period="2024", region="Global",
         industry="Technology", section="4.4 Corporate Activity > Productivity Trends",
         quote="In the software development domain, two major studies provided complementary "
               "evidence of AI's impact... junior developers experienced productivity increases of "
               "21–40%, while senior developers saw more modest gains of 7–16%.",
         tags=["equalizing-effect"]),
    fact("stan-coding-task-completion", STAN, "productivity",
         "Coding task completion increase",
         "A field experiment with 4,867 developers found AI assistance increased task completion by 26.08% on average.",
         value=26.08, unit="percent", period="2024", region="Global",
         industry="Technology", section="4.4 Corporate Activity > Productivity Trends",
         quote="A field experiment with 4,867 developers found that AI assistance increased task "
               "completion by 26.08% on average."),
    fact("stan-integration-productivity-link", STAN, "productivity",
         "Productivity link to AI integration depth",
         "Organizations with high AI integration showed a 72% probability of significant productivity improvement, compared to just 3.4% for organizations with minimal integration.",
         value=72, unit="percent", period="2024", region="Global",
         section="4.4 Corporate Activity > Adoption and Integration",
         quote="A survey conducted by Romanian researchers of 233 employees found that "
               "organizations with high AI integration showed a 72% probability of significant "
               "productivity improvements, compared to just 3.4% for those with minimal "
               "integration."),
    fact("stan-workforce-expectations", STAN, "workforce_impact",
         "Executive workforce expectations",
         "31% of McKinsey-surveyed executives expect AI to reduce workforce size over the next three years, while only 19% foresee an increase.",
         value=31, unit="percent", period="2024-2027", region="Global",
         section="4.4 Corporate Activity > Workforce Impact",
         quote="A McKinsey survey of executives found that 31% expect AI to reduce workforce size, "
               "while only 19% foresee an increase."),
    fact("stan-industrial-robots-installed-2023", STAN, "robotics",
         "Industrial robots installed worldwide",
         "541,000 industrial robots were installed worldwide in 2023, a 2.2% decrease from 2022 and the first year-over-year decline since 2019.",
         value=541000, unit="units", period="2023", region="Global",
         section="4.5 Robot Deployments > Aggregate Trends",
         quote="In 2023, industrial robot installations decreased slightly, with 541,000 units "
               "marking a 2.2% decrease from 2022. This reflects the first year-over-year decrease "
               "since 2019."),
    fact("stan-industrial-robots-stock-2023", STAN, "robotics",
         "Global operational stock of industrial robots",
         "The global operational stock of industrial robots reached 4,282,000 units in 2023, up from 3,904,000 in 2022.",
         value=4282000, unit="units", period="2023", region="Global",
         section="4.5 Robot Deployments > Aggregate Trends",
         quote="The global operational stock of industrial robots reached 4,282,000 in 2023, up "
               "from 3,904,000 in 2022."),
    fact("stan-collaborative-robots-share-2023", STAN, "deployment_type",
         "Collaborative robot share of new installations",
         "Collaborative robots represented 10.5% of all new industrial robot installations in 2023, up from just 2.8% in 2017.",
         value=10.5, unit="percent", period="2023", region="Global",
         segment_type="deployment", segment_name="Collaborative Robots",
         section="4.5 Robot Deployments > Traditional vs. Collaborative Robots",
         quote="In 2017, collaborative robots accounted for just 2.8% of all new industrial robot "
               "installations. By 2023, the number rose to 10.5%."),
    fact("stan-china-robots-2023", STAN, "robotics",
         "China industrial robot installations",
         "China installed 276,300 industrial robots in 2023, capturing 51.1% of the global total, up from 20.8% in 2013 when it first surpassed Japan.",
         value=276300, unit="units", period="2023", region="China",
         section="4.5 Robot Deployments > By Geographic Area",
         quote="In 2023, China led the world with 276,300 industrial robot installations, six times "
               "more than Japan's 46,100 and 7.3 times more than the United States' 37,600. Since "
               "surpassing Japan in 2013 as the leading installer of industrial robots, China has "
               "significantly widened the gap with the nearest country. In 2013, China's "
               "installations accounted for 20.8% of the global total, reaching 51.1% by 2023."),
    fact("stan-service-robots-transport-2023", STAN, "robotics",
         "Service robots in transportation and logistics",
         "113,000 service robots were installed in transportation and logistics in 2023, the largest service robot application category.",
         value=113000, unit="units", period="2023", region="Global",
         industry="Transportation and Logistics",
         section="4.5 Robot Deployments > Country-Level Data on Service Robotics",
         quote="In 2023, more service robots were installed for every application category than in "
               "2022, with the exception of medical robots. (Figure 4.5.8: Transportation and "
               "logistics — 113,000 units in 2023, up from 86,000 in 2022.)",
         tags=["robotics"]),
    fact("stan-ai-job-postings-us-2024", STAN, "labor_market",
         "AI share of US job postings",
         "AI-related jobs accounted for 1.8% of all American job postings in 2024, up from 1.4% in 2023.",
         value=1.8, unit="percent", period="2024", region="United States",
         section="4.2 Jobs > Global AI Labor Demand",
         quote="In 2023, AI-related jobs accounted for 1.4% of all American job postings. In 2024, "
               "that number increased to 1.8%."),
    fact("stan-ai-job-postings-top-country-2024", STAN, "labor_market",
         "Top country by AI job posting share",
         "Singapore led all geographic areas in the share of job postings requiring AI skills in 2024, at 3.27%, followed by Luxembourg (1.99%) and Hong Kong (1.89%).",
         value=3.27, unit="percent", period="2024", region="Singapore",
         section="4.2 Jobs > Global AI Labor Demand",
         quote="In 2024, Singapore (3.2%), Luxembourg (2%), and Hong Kong (1.9%) led in this "
               "metric."),
    fact("stan-us-sector-information-2024", STAN, "labor_market",
         "AI job posting share in Information sector",
         "The Information sector had the highest share of AI-related job postings among US sectors in 2024, at 9.33%, up 79.56% year-over-year.",
         value=9.33, unit="percent", period="2024", region="United States", industry="Information",
         section="4.2 Jobs > US AI Labor Demand by Sector",
         quote="Figure 4.2.7, \"AI job postings (% of all job postings) in the United States by "
               "sector, 2023 vs. 2024\": Information 9.33% (+79.56%), up from 5.19% in 2023."),
    fact("stan-genai-job-postings-growth-us-2024", STAN, "labor_market",
         "US generative AI job posting growth",
         "US job postings citing generative AI skills reached 66,635 in 2024, up 323% year-over-year.",
         value=66635, unit="count", period="2024", region="United States",
         section="4.2 Jobs > US AI Labor Demand by Skill Cluster", tags=["generative-ai"],
         quote="In 2024, year-over-year U.S. job postings citing generative AI skills increased by "
               "more than a factor of three. (Figure 4.2.5: Generative artificial intelligence — "
               "66,635 postings in 2024, +323%, up from 15,741 in 2023.)"),
    fact("stan-ai-talent-concentration-top", STAN, "labor_market",
         "Top country by AI talent concentration",
         "Israel had the highest concentration of AI talent among LinkedIn members in 2024, at 1.98%, followed by Singapore (1.64%) and Luxembourg (1.44%).",
         value=1.98, unit="percent", period="2024", region="Israel",
         section="4.2 Jobs > AI Talent",
         quote="In 2024, the countries with the highest concentrations of AI talent include Israel "
               "(2.0%), Singapore (1.6%), and Luxembourg (1.4%)."),
    fact("stan-ai-talent-gender-split-2024", STAN, "labor_market",
         "Global AI talent gender split",
         "69.5% of AI professionals on LinkedIn are estimated to be male in 2024, compared with 30.5% female, a ratio that has remained stable over time.",
         value=69.46, unit="percent male", period="2024", region="Global",
         section="4.2 Jobs > AI Talent",
         quote="In 2024, it estimates that 69.5% of AI professionals on the platform are male, "
               "while 30.5% are female. This ratio has remained remarkably stable over time."),
    fact("stan-claude-occupation-share", STAN, "key_finding",
         "AI usage concentration by occupation (Anthropic study)",
         "Computer and mathematical occupations accounted for 37.2% of all Claude.ai AI interactions analyzed, far more than their 3.4% share of the US workforce.",
         value=37.2, unit="percent", period="2025", region="United States",
         industry="Computer and Mathematical",
         section="4.2 Jobs > Highlight: Measuring AI's Current Economic Integration",
         quote="The analysis reveals that while all sectors make some use of current AI, the "
               "dominant sectors are technical and creative. As shown in Figure 4.2.24, computer "
               "and mathematical occupations dominate, accounting for 37.2% of all AI interactions."),
    fact("stan-claude-task-depth", STAN, "key_finding",
         "Depth of AI task usage within occupations",
         "About 36% of occupations use AI for at least a quarter of their associated tasks, but only about 4% show AI usage across 75% or more of their tasks, indicating wholesale job automation is not yet occurring.",
         value=36, unit="percent", period="2025", region="United States",
         section="4.2 Jobs > Highlight: Measuring AI's Current Economic Integration",
         quote="The Anthropic study finds that approximately 36% of occupations use AI for at least "
               "a quarter of their associated tasks, indicating substantial penetration beyond "
               "technical fields. However, deep integration remains rare: Only about 4% of "
               "occupations show AI associated usage across 75% or more of their tasks, suggesting "
               "that wholesale automation of entire job categories is not yet occurring."),
    fact("stan-claude-augmentation-vs-automation", STAN, "key_finding",
         "Augmentation vs. automation pattern in AI use",
         "57% of Claude.ai conversations demonstrate augmentative patterns (enhancing human capabilities) while 43% show automation patterns, suggesting current AI use complements rather than replaces workers.",
         value=57, unit="percent", period="2025", region="United States",
         section="4.2 Jobs > Highlight: Measuring AI's Current Economic Integration",
         quote="As shown in Figure 4.2.27, 57% of AI interactions demonstrate augmentative patterns "
               "(enhancing human capabilities) while 43% show automation patterns. This split "
               "suggests current AI implementation tends toward complementing rather than replacing "
               "human workers."),
]


def _load_json(path):
    with open(path) as f:
        return json.load(f)


def validate(facts, schema, sources):
    """Minimal, dependency-free validation against schema.json's shape."""
    errors = []
    props = schema["properties"]
    required = set(schema["required"])
    allowed_categories = set(props["category"]["enum"])
    seen_ids = set()

    for i, entry in enumerate(facts):
        where = entry.get("id", f"<index {i}>")

        missing = required - entry.keys()
        if missing:
            errors.append(f"{where}: missing required fields {sorted(missing)}")

        unknown = set(entry.keys()) - set(props.keys())
        if unknown:
            errors.append(f"{where}: unknown fields {sorted(unknown)}")

        fact_id = entry.get("id", "")
        if not ID_PATTERN.match(fact_id):
            errors.append(f"{where}: id '{fact_id}' does not match slug pattern")
        if fact_id in seen_ids:
            errors.append(f"{where}: duplicate id '{fact_id}'")
        seen_ids.add(fact_id)

        if entry.get("category") not in allowed_categories:
            errors.append(f"{where}: invalid category '{entry.get('category')}'")

        source_id = entry.get("source_id")
        if source_id not in sources:
            errors.append(f"{where}: unknown source_id '{source_id}'")

        if not isinstance(entry.get("finding"), str) or not entry["finding"].strip():
            errors.append(f"{where}: 'finding' must be a non-empty string")

        value = entry.get("value")
        if value is not None and not isinstance(value, (int, float)):
            errors.append(f"{where}: 'value' must be a number or null")

        quote = entry.get("quote")
        if quote is not None and (not isinstance(quote, str) or not quote.strip()):
            errors.append(f"{where}: 'quote' must be a non-empty string or null")

    return errors


def main():
    schema = _load_json(SCHEMA_PATH)
    sources = _load_json(SOURCES_PATH)

    errors = validate(FACTS, schema, sources)
    if errors:
        print(f"Validation failed with {len(errors)} error(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        sys.exit(1)

    with open(OUTPUT_PATH, "w") as f:
        json.dump(FACTS, f, indent=2)
        f.write("\n")

    print(f"Wrote {len(FACTS)} validated facts to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
