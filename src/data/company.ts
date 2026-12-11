// Real Decyphr copy taken from the live decyphr.com pages.
export const timeline = [
  { year: "2010", title: "First independent project", text: "Started with our first Business Analytics Project." },
  { year: "2016", title: "Reached Milestone 10!", text: "Completed 10 successful implementations." },
  { year: "2018", title: "First Offshore Client", text: "" },
  { year: "2020", title: "5 Offshore Clients", text: "Successfully onboarded five offshore clients." },
  { year: "2022", title: "From Consulting to Company", text: "Rebranded ourselves and consolidated all projects under one hood called Decyphr." },
];

export const testimonials = [
  { quote: "Decyphr's outstanding work on our Enterprise Data Warehouse has revolutionized our data management and analytics capabilities. Their expertise, professionalism, and seamless integration exceeded all expectations. A highly recommended solution for any organization seeking to harness the power of data-driven insights!", name: "Sumant Bakshi", role: "Co-Founder | Tech Plus Talent" },
  { quote: "Decyphr did an amazing job of setting up our Enterprise Data Warehouse from scratch and getting all our data under a single roof. We are currently undergoing our Yardi implementation and the folks are on top of it.", name: "Jacob Keating", role: "Head of Investments | Promise Homes" },
  { quote: "Working with Decyphr has been an absolute pleasure. Their team of skilled professionals is not only knowledgeable in their field but also dedicated to providing top-notch service and support. They took the time to understand our unique needs and developed a tailored solution that exceeded our expectations. I cannot recommend Decyphr highly enough for any business seeking innovative Accounting and software solutions and exceptional customer care. Suvadeep is a great listener and leads the team and was always there to help us with any request.", name: "Venugopal Hegade M R", role: "Senior Manager, ResiSupport" },
];

export const pillars = [
  { title: "Collaborative Approach", text: "We do not keep business dependencies rather we empower self functions." },
  { title: "Project Planning", text: "Whether you're starting from scratch or advanced, we help you plan." },
  { title: "Business Intelligence", text: "We help you plan the entire budget, in order to have optimized expenditure." },
];

export const featuredServices = [
  { slug: "cloud-infra-deployment", text: "Accelerating innovation and scalability with secure, cutting-edge cloud infrastructure solutions." },
  { slug: "financial-planning-analysis", text: "Driving business growth with strategic financial insights and expert forecasting." },
  { slug: "accounting-support", text: "Elevating financial integrity with precision accounting and regulatory compliance expertise." },
  { slug: "application-management", text: "Optimizing performance and ensuring seamless experiences with comprehensive application support." },
  { slug: "data-aggregation-mining", text: "" },
  { slug: "erp-implementation", text: "Streamlining operations and maximizing efficiency with tailored enterprise resource planning solutions." },
];

// About page list: label, and the service page it links to (if one exists)
export const aboutServices = [
  ["Enterprise Data Warehouse", "enterprise-data-warehouse"],
  ["ERP Implementation and Support", "erp-implementation"],
  ["Financial Planning and Analysis", "financial-planning-analysis"],
  ["Application Management", "application-management"],
  ["Accounting Support", "accounting-support"],
  ["Cloud Infra Deployment", "cloud-infra-deployment"],
  ["IT Infrastructure Management", "it-infra-management"],
  ["Database Development", "database-development"],
  ["Data Analytics", "data-analytics"],
  ["Python Programming", "python-modules"],
  ["Data Aggregation and Mining", "data-aggregation-mining"],
  ["Ethical Web Scraping", "/web-scraping/"],
  ["Microsoft Dynamics AX", "microsoft-dynamics"],
  ["Yardi", "yardi-voyager"],
  ["NetSuite", "netsuite"],
  ["Sage", "/sage/"],
  ["Application Development", "application-development"],
] as const;
