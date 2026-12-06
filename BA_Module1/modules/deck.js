module.exports = {
  n: 1, file: "Business_Analytics_Module1.pptx", short: "Module 1",
  slides: [
    ["title", { title: "Business Analytics", subtitle: "Foundations, framework, data management and data-driven business models", meta: "Module 1  |  From raw data to better decisions" }],
    ["objectives", { items: [
      "Define business analytics and explain why organizations rely on it",
      "Distinguish descriptive, predictive and prescriptive analytics",
      "Walk through the eight-stage business analytics framework",
      "Explain data collection, management, governance, cleaning, integration, warehousing and ETL, and recognize data-driven business models" ] }],
    ["table", { title: "Roadmap", cols: ["Part", "Topics", "Key question"], colW: [2.3, 6.0, 3.83], rowH: 0.7, fs: 16, rows: [
      ["1. Introduction", "Definition, importance, three types of analytics", "Why analytics?"],
      ["2. The framework", "Eight stages from data collection to refinement", "How does the work flow?"],
      ["3. Data foundations", "Collection, management and governance", "Is our data usable and safe?"],
      ["4. Data pipeline", "Cleaning, integration, warehousing, ETL", "How is data made analysis-ready?"],
      ["5. Business models", "Nine ways companies create value from data", "How does data make money?"] ] }],

    ["section", { n: 1, title: "Introduction to business analytics", sub: "What it is, why it matters and its three types" }],
    ["bullets", { title: "What is business analytics?", items: [
      ["Definition.", "The use of data, statistical analysis and quantitative methods to analyze business performance and generate actionable insights."],
      ["Activities.", "Collecting, interpreting and analyzing data to inform decisions, identify trends and solve business problems."],
      ["Core objective.", "Enable organizations to use data to improve decision-making, enhance efficiency and drive growth."] ],
      why: "Business analytics plays a critical role in helping organizations make smarter decisions, drive growth and stay competitive in a data-driven world.", whyHead: "Big picture", whyH: 3.4 }],
    ["compare", { title: "Three main types of analytics", h: 3.7, cols: [
      { head: "Descriptive", items: ["Understands historical data and identifies patterns or trends", "Answers: “What happened?”"] },
      { head: "Predictive", items: ["Uses statistical models and machine learning to forecast outcomes from historical data", "Answers: “What could happen?”"] },
      { head: "Prescriptive", items: ["Goes a step further by recommending actions to optimize outcomes", "Answers: “What should we do?”"] } ],
      note: "Used together, the three types let companies make more informed, data-driven decisions.", noteHead: "Working together" }],
    ["table", { title: "Why business analytics matters", cols: ["Benefit", "What it delivers"], colW: [3.4, 8.73], rowH: 0.6, fs: 15, rows: [
      ["Data-driven decisions", "Informed choices instead of intuition alone, leading to better outcomes"],
      ["Improved efficiency", "Finds inefficiencies, streamlines operations, reduces costs, improves productivity"],
      ["Enhanced customer insights", "Reveals preferences, behaviors and needs to personalize marketing and service"],
      ["Competitive advantage", "Spots emerging trends and market changes ahead of competitors"],
      ["Risk management", "Predictive and prescriptive analytics identify and mitigate financial, operational or market risks"],
      ["Performance measurement", "Tracks key performance indicators (KPIs) against objectives for continuous improvement"],
      ["Innovation", "Industry trends, feedback and technologies inspire new products, services and business models"] ] }],
    ["bullets", { title: "Descriptive analytics: what happened?", items: [
      ["What it is.", "The most basic form of data analysis: summarizing historical data to see patterns, trends and relationships."],
      ["Key features.", "Data aggregation; insight into past performance; common tools are dashboards, reports and visualization."],
      ["Examples.", "Monthly sales reports of units sold and popular products; customer satisfaction survey trends."],
      ["Limit.", "It shows the current state and emerging patterns but not the future, and it suggests no actions."] ],
      why: "Helps businesses understand their current state and spot emerging patterns and behaviors.", whyHead: "Importance", whyH: 2.6 }],
    ["bullets", { title: "Predictive analytics: what could happen?", items: [
      ["What it is.", "Uses statistical models and machine learning to forecast future outcomes from historical data."],
      ["Key features.", "Forecasting future trends; probability and risk analysis. Tools: regression analysis, machine learning, time series analysis, decision trees."],
      ["Examples.", "Predicting customer churn; forecasting next quarter’s sales; predicting stock prices or market movements."] ],
      why: "Lets businesses anticipate trends and make proactive decisions. Especially useful for risk management, demand forecasting and customer experience.", whyHead: "Importance", whyH: 3.3 }],
    ["bullets", { title: "Prescriptive analytics: what should we do?", items: [
      ["What it is.", "Goes a step beyond prediction: it also recommends actions to achieve desired results."],
      ["Key features.", "Decision optimization and advanced algorithms. Tools: linear programming, simulation models, decision analysis."],
      ["Examples.", "Recommending the best pricing strategy; suggesting campaigns for the segments most likely to convert; optimizing inventory levels."] ],
      why: "Helps businesses optimize processes, make better decisions and improve operational efficiency by suggesting actionable steps.", whyHead: "Importance", whyH: 3.3 }],
    ["table", { title: "Comparing the three types", cols: ["Type", "Focus", "Key question", "Tools", "Example"], colW: [1.9, 2.4, 1.9, 3.1, 2.83], rowH: 0.95, fs: 14, rows: [
      ["Descriptive", "Summarizing past data", "What happened?", "Dashboards, reports, data visualization", "Analyzing sales performance from last quarter"],
      ["Predictive", "Forecasting future outcomes", "What could happen?", "Statistical models, machine learning, regression", "Predicting future sales growth"],
      ["Prescriptive", "Recommending actions for optimization", "What should we do?", "Optimization algorithms, decision trees, simulations", "Recommending pricing strategies to maximize profit"] ] }],

    ["section", { n: 2, title: "The business analytics framework", sub: "A structured, iterative approach from data to action" }],
    ["flow", { title: "Eight stages of the framework", laneH: 1.5, lanes: [
      { label: "FROM DATA TO INSIGHT", boxes: [["1. Collect", "gather data from sources"], ["2. Clean", "prepare for analysis"], ["3. Analyze", "derive insights"], ["4. Visualize", "report to stakeholders"]] },
      { label: "FROM INSIGHT TO IMPACT", boxes: [["5. Decide", "inform strategy"], ["6. Act", "implement"], ["7. Monitor", "track performance"], ["8. Refine", "improve and repeat"]] } ],
      noteHead: "A cycle, not a line", note: "Insights lead to decisions, implementation and evaluation, and the process is refined from feedback: continuous improvement is a key aspect.", noteH: 1.1 }],
    ["bullets", { title: "Stage 1: Data collection and acquisition", items: [
      ["Internal data.", "Company databases, CRM systems, ERP systems, transaction logs."],
      ["External data.", "Market trends, social media, competitor data, industry reports."],
      ["Big data.", "Unstructured data such as text, images and sensor data may also be relevant."] ],
      why: "Data warehouses, cloud storage, APIs, databases and web scraping. Data comes from internal systems (sales, marketing, finance, operations) or external sources.", whyHead: "Tools and sources", whyH: 3.6 }],
    ["bullets", { title: "Stage 2: Data cleaning and preparation", items: [
      ["Goal.", "Ensure the data is accurate, consistent and free from errors before analysis."],
      ["Data cleansing.", "Handle missing data, correct errors, remove duplicates."],
      ["Data transformation.", "Normalization, categorization, aggregation."],
      ["Data enrichment.", "Add external data to fill gaps or enhance insights."] ],
      why: "Data wrangling tools, ETL processes, Excel, Python (Pandas) and SQL.", whyHead: "Tools", whyH: 2.2 }],
    ["table", { title: "Stage 3: Data analysis", cols: ["Method", "Purpose", "Example"], colW: [2.8, 5.1, 4.23], rowH: 0.85, fs: 16, rows: [
      ["Descriptive", "Summarize historical data to understand past performance", "Analyzing past sales data to determine trends"],
      ["Predictive", "Use statistical models and machine learning to forecast outcomes", "Forecasting next quarter’s sales from historical trends"],
      ["Prescriptive", "Recommend actions based on analysis and optimization", "Suggesting inventory levels from sales predictions"] ],
      note: "Excel, R, Python (scikit-learn, statsmodels), SAS, SPSS, Tableau, Power BI, SQL. This is the core stage, where methods uncover insights, trends and patterns.", noteHead: "Tools", noteH: 1.2 }],
    ["bullets", { title: "Stage 4: Data visualization and reporting", items: [
      ["Why.", "Results must be presented clearly and in an actionable way; visualization communicates insights to stakeholders in an easily digestible format."],
      ["Dashboards.", "Interactive reports showing real-time or periodic data."],
      ["Charts and graphs.", "Visual representations that spot trends and outliers."],
      ["Reports.", "Detailed written or PDF reports summarizing key findings."] ],
      why: "Tableau, Power BI, Google Data Studio, Qlik, D3.js.", whyHead: "Tools", whyH: 1.9 }],
    ["steps", { title: "Stage 5: Decision making", items: [
      ["Strategic", "Long-term business strategy, such as entering new markets."],
      ["Tactical", "Medium-term decisions that influence operations, such as marketing campaigns."],
      ["Operational", "Day-to-day decisions, such as adjusting inventory levels or optimizing the supply chain."] ],
      footHead: "Tools and people", foot: "Insights drive decisions, often with collaboration across teams and executives approving strategic actions. Tools: BI tools, decision support systems (DSS) and integrated enterprise systems." }],
    ["compare", { title: "Stages 6 and 7: Act, then monitor", h: 3.7, cols: [
      { head: "6. Action and implementation", items: ["Operationalize insights: put them into business practice", "Automation: analytics can trigger actions without human intervention", "Tools: CRM software, marketing automation, ERP, supply chain tools"] },
      { head: "7. Monitoring and evaluation", items: ["Performance metrics: track KPIs to evaluate success", "Continuous feedback loop: adjust strategies from monitoring results", "Tools: BI tools, performance dashboards, A/B testing, KPI tracking"] } ],
      note: "Continuous monitoring shows whether expected outcomes are being achieved and allows adjustments along the way.", noteHead: "Why monitor?" }],
    ["bullets", { title: "Stage 8: Refining and iterating", items: [
      ["Ongoing process.", "Outcomes and monitoring may require refining both the business strategy and the analytics process itself."],
      ["Feedback integration.", "Use lessons learned to improve future data collection and analysis."],
      ["Model refinement.", "Refine predictive and prescriptive models for more accurate forecasts and recommendations."] ],
      why: "Machine learning models, model evaluation tools and continuous data integration. The iterative process ensures continuous improvement.", whyHead: "Tools", whyH: 3.0 }],

    ["section", { n: 3, title: "Data foundations", sub: "Collection, management and governance: gathering data, keeping it usable, handling it responsibly" }],
    ["compare", { title: "Sources of data", h: 4.0, cols: [
      { head: "Internal data", items: ["Enterprise systems: ERP, CRM, financial systems", "Transactional data: sales, customer service logs, order histories", "Operational data: production, supply chain, inventory", "Employee data: HR systems, feedback, evaluations"] },
      { head: "External data", items: ["Market data: competitors, industry reports, trends", "Customer data: social media, reviews, surveys", "Public data: government databases, open data, weather", "Third-party providers: data bought from vendors or aggregators"] } ],
      note: "Collection is the foundational step: how data is collected strongly affects the insights derived later.", noteHead: "Why it matters" }],
    ["steps", { title: "Types of data", items: [
      ["Structured", "Organized data, typically in databases, such as sales or inventory data."],
      ["Unstructured", "Data with no specific format, such as emails, social media posts, videos and images."],
      ["Semi-structured", "Data with some organization, such as XML files or JSON documents."] ],
      footHead: "Quality", foot: "Effective collection provides accurate, relevant and timely information. Incomplete, inconsistent or inaccurate data can lead to misleading insights and poor decisions." }],
    ["bullets", { title: "Methods of data collection", items: [
      ["Surveys and questionnaires.", "Feedback collected directly from customers, employees or stakeholders."],
      ["Web scraping.", "Extracting data from websites for analysis."],
      ["Sensors and IoT.", "Devices that collect real-time data from machines, traffic or smart products."],
      ["APIs.", "Extracting data from external systems and platforms through interfaces."],
      ["Transactional logs.", "Data collected automatically as a result of transactions, such as purchase history."] ],
      why: "Each method suits different sources: direct feedback, websites, devices, other systems or transaction records.", whyHead: "Choosing a method", whyH: 2.4 }],
    ["table", { title: "Data management: key aspects", cols: ["Aspect", "Purpose"], colW: [3.4, 8.73], rowH: 0.78, fs: 16, rows: [
      ["Data integration", "Combine data from multiple sources into a comprehensive dataset, often through ETL"],
      ["Data storage", "Store data in systems that allow efficient retrieval, analysis and processing"],
      ["Data quality management", "Keep data accurate, complete and consistent through cleaning and enrichment"],
      ["Data accessibility", "Let authorized personnel access data easily while maintaining security and privacy"],
      ["Backup and recovery", "Recover data in case of loss or corruption"] ] }],
    ["compare", { title: "Where data is stored", h: 3.9, cols: [
      { head: "Databases", items: ["Relational (SQL)", "Non-relational (NoSQL)"] },
      { head: "Data lakes", items: ["Hold vast amounts of raw data", "Structured and unstructured", "Typically in its native format"] },
      { head: "Data warehouses", items: ["Centralized repositories for analytical processing", "Structured data", "Often used for business intelligence"] } ],
      note: "Examples in the file: data lakes use Hadoop, Amazon S3 or Azure Data Lake; warehouses use Amazon Redshift, Google BigQuery or Azure SQL Data Warehouse.", noteHead: "Tools" }],
    ["table", { title: "Data management tools", cols: ["Category", "Examples"], colW: [4.0, 8.13], rowH: 0.8, fs: 17, rows: [
      ["Database management systems (DBMS)", "MySQL, PostgreSQL, MongoDB, Oracle"],
      ["ETL tools", "Apache Nifi, Talend, Informatica"],
      ["Data warehouses", "Amazon Redshift, Google BigQuery, Microsoft Azure SQL Data Warehouse"],
      ["Data lakes", "Hadoop, Amazon S3, Microsoft Azure Data Lake"] ] }],
    ["bullets", { title: "Data governance: key principles", items: [
      ["Ownership and stewardship.", "Responsible individuals or teams manage data quality and integrity."],
      ["Policies and procedures.", "Rules for how data is collected, processed, accessed and used."],
      ["Data security.", "Protect sensitive data from unauthorized access, breaches and misuse, using encryption (in transit and at rest) and access controls."],
      ["Data privacy.", "Comply with laws on personal or sensitive data (for example GDPR, CCPA)."],
      ["Compliance standards.", "Industry regulations such as HIPAA for healthcare and SOX for financial data."] ],
      why: "Governance covers the availability, usability, integrity and security of data across its lifecycle.", whyHead: "Definition", whyH: 2.4 }],
    ["compare", { title: "Governance framework and benefits", h: 3.8, cols: [
      { head: "Framework components", items: ["Data governance committee: a cross-functional team that sets policies and oversees implementation", "Governance tools: metadata management, data lineage, data catalogs (Collibra, Alation, Informatica)"] },
      { head: "Benefits", items: ["Improved data quality", "Compliance and fewer penalties", "Data transparency across its lifecycle", "Risk mitigation: fewer breaches and legal violations"] } ],
      note: "Together with collection and management, governance makes data useful for analytics and also protected and compliant.", noteHead: "Why govern?" }],
    ["steps", { title: "How the three fit together", items: [
      ["Data collection", "Gathers the right data from various sources: the foundation for analysis."],
      ["Data management", "Organizes, stores and maintains data so it is available and ready for analysis."],
      ["Data governance", "Ensures data is handled responsibly, securely and compliantly across its lifecycle."] ],
      footHead: "Together", foot: "A cohesive strategy keeps data useful for analytics and also protected and compliant with regulations." }],

    ["section", { n: 4, title: "The data pipeline", sub: "Cleaning, integration, warehousing and ETL" }],
    ["table", { title: "Data cleaning tasks", cols: ["Task", "What it does", "Example"], colW: [2.9, 4.9, 4.33], rowH: 0.64, fs: 15, rows: [
      ["Removing duplicates", "Eliminates duplicate records that distort analysis", "The same customer entered several times with slight variations"],
      ["Handling missing data", "Imputation, deletion or flagging", "Fill with mean, median or mode"],
      ["Standardization", "Makes formats consistent across the dataset", "All dates converted to YYYY-MM-DD"],
      ["Error correction", "Fixes inaccurate values", "Typos in customer names or addresses"],
      ["Outlier detection", "Finds values far outside the typical range", "$1,000,000 spending when the rest are below $100,000"] ],
      note: "Excel (small datasets), Python with Pandas and NumPy, OpenRefine (large datasets) and Trifacta Wrangler.", noteHead: "Tools", noteH: 1.0 }],
    ["steps", { title: "Handling missing data", items: [
      ["Imputation", "Fill missing values with the mean, median or mode, or use predictive models."],
      ["Deletion", "Remove rows or columns that have excessive missing data."],
      ["Flagging", "Mark missing values for special handling or review."] ],
      footHead: "Goal", foot: "Data that is accurate, consistent and ready for analysis. Choose the approach that fits how much data is missing and how it will be used." }],
    ["table", { title: "Data integration: a unified view", cols: ["Aspect", "What it means", "Example"], colW: [2.9, 4.9, 4.33], rowH: 0.8, fs: 15, rows: [
      ["Source consolidation", "Bring diverse sources together for unified analysis", "Combine transaction data with marketing campaign data"],
      ["Data transformation", "Convert formats and structures into a consistent form", "Unify addresses into city, state, postal code"],
      ["Data mapping", "Align related datasets correctly", "Map customer IDs from sales to customer support"],
      ["Real-time vs. batch", "Live data versus periodic updates", "Retail sales in real time; monthly financial reports in batches"] ],
      note: "Talend, Apache Nifi, Microsoft SSIS and Fivetran.", noteHead: "Tools", noteH: 0.9 }],
    ["steps", { title: "Data warehousing: key features", items: [
      ["Centralized", "One place where data from many sources is stored."],
      ["Subject-oriented", "Organized around subjects such as customers, products and sales."],
      ["Time-variant", "Stores historical data, enabling time-series analysis."],
      ["Non-volatile", "Read-only data that is not frequently changed, for consistent reporting."] ],
      footHead: "Purpose", foot: "A warehouse holds integrated, cleaned data for reporting and analysis; for example, analyzing sales performance trends over the last 10 years." }],
    ["compare", { title: "Types and solutions of data warehouses", h: 3.7, cols: [
      { head: "Types", items: ["Enterprise data warehouse (EDW): organization-wide", "Operational data store (ODS): short-term, transactional, for operational reporting", "Data marts: smaller versions for departments or business units"] },
      { head: "Popular solutions", items: ["Amazon Redshift: cloud-based", "Google BigQuery: fast, serverless", "Snowflake: scalable and flexible in the cloud", "Microsoft Azure Synapse Analytics: warehousing, big data and machine learning"] } ],
      note: "Warehouses are optimized for historical analysis and performance metrics.", noteHead: "Remember" }],
    ["flow", { title: "ETL: Extract, Transform, Load", laneH: 1.7, lanes: [
      { label: "THE THREE STEPS", boxes: [["Extract", "pull data from databases, cloud services, APIs, spreadsheets or flat files"], ["Transform", "clean, standardize and aggregate to fit the warehouse schema"], ["Load", "load into a data warehouse or data lake for reporting and analysis"]] } ],
      noteHead: "Examples", note: "Extract customer orders from an e-commerce platform and financial data from an accounting system; convert addresses to a standard format and calculate total sales; upload the result to BigQuery or Redshift.", noteH: 1.5, noteGap: 0.2 }],
    ["compare", { title: "ETL versus ELT, and ETL tools", h: 3.7, cols: [
      { head: "ETL", items: ["Extract, transform, then load into the warehouse"] },
      { head: "ELT", items: ["Extract and load directly into the destination warehouse", "Transform inside the warehouse itself"] },
      { head: "ETL tools", items: ["Apache Nifi: automates data flow", "Talend: powerful ETL and integration", "Informatica PowerCenter", "Apache Airflow: schedules and monitors workflows"] } ],
      note: "Cleaning, integration, warehousing and ETL together ensure data is clean, integrated and properly stored for meaningful analysis and decisions.", noteHead: "Summary" }],

    ["section", { n: 5, title: "Data-driven business models", sub: "Using data as a core asset to create value" }],
    ["bullets", { title: "What is a data-driven business model?", items: [
      ["Definition.", "A model that uses data as a core asset to create value, optimize processes and innovate offerings."],
      ["Enabler.", "Data drives decisions, customer experiences, operational efficiency and overall growth."],
      ["What companies can do.", "Understand customers better, personalize products, streamline operations and create entirely new business models."] ],
      why: "Nine types follow: data as a product, personalization, subscription, freemium, advertising, platform, predictive and decision support, operational optimization, and innovation.", whyHead: "Coming next", whyH: 3.4 }],
    ["table", { title: "Data-driven business models (1 to 5)", cols: ["Model", "How data creates value", "Examples", "Benefits"], colW: [2.7, 3.7, 3.2, 2.53], rowH: 0.86, fs: 13.5, rows: [
      ["1. Data as a product", "The data itself is sold as insights or services", "Nielsen (market research); The Weather Company", "Revenue generation; scalable"],
      ["2. Personalization", "Tailored experiences, products and services", "Amazon, Netflix recommendations", "Engagement; higher conversion"],
      ["3. Subscription", "Data tailors offerings and keeps customers engaged", "Salesforce, HubSpot; Birchbox", "Long-term revenue; customer insights"],
      ["4. Freemium", "Usage data targets premium offers", "Spotify, LinkedIn", "Customer acquisition; data-driven upselling"],
      ["5. Advertising", "User data targets relevant ads", "Google, Facebook; programmatic ads", "Better ROI; scalability"] ] }],
    ["table", { title: "Data-driven business models (6 to 9)", cols: ["Model", "How data creates value", "Examples", "Benefits"], colW: [2.7, 3.7, 3.2, 2.53], rowH: 1.05, fs: 14, rows: [
      ["6. Platform (marketplace)", "Connects buyers and sellers; optimizes matching and pricing", "Airbnb; Uber (surge pricing)", "Network effects; optimized experiences"],
      ["7. Predictive and decision support", "Predicts trends, behavior and market conditions", "Banks (loan risk); Walmart (inventory)", "Better decisions; risk reduction"],
      ["8. Operational optimization", "Finds bottlenecks and inefficiencies in internal operations", "GE, Siemens (predictive maintenance); FedEx, UPS (routes)", "Cost savings; productivity"],
      ["9. Innovation", "Creates new products, services and processes", "Tesla; Apple (Apple Pay, Fitness+)", "Continuous innovation; competitive advantage"] ] }],
    ["takeaways", { items: [
      "Business analytics turns data into actionable insights, using descriptive, predictive and prescriptive methods.",
      "The eight-stage framework runs from data collection to monitoring and is a continuous, iterative cycle.",
      "Collection, management and governance make data useful, organized, secure and compliant.",
      "Cleaning, integration, warehousing and ETL deliver clean, unified data ready for analysis.",
      "Data-driven business models, from personalization to platforms, turn data into a core asset." ],
      next: "Module 2: Introduction to R programming in business analytics.", check: "Which of the eight framework stages would you start with, and which stage feeds back into it?" }],
    ["bullets", { title: "Up next: Module 2, R programming", items: [
      ["Data exploration and analysis.", "R lets businesses explore large datasets, uncover trends and patterns, and summarize key metrics."],
      ["Statistical modeling and forecasting.", "From simple descriptive statistics to predictive models: regression, time-series forecasting and hypothesis testing."],
      ["Data visualization.", "Libraries such as ggplot2 create bar charts, line graphs, scatter plots and heatmaps."] ],
      why: "R has a rich set of statistical tools, data manipulation capabilities and visualization features, and is widely used in business analytics.", whyHead: "Why R?", whyH: 3.4 }]
  ]
};
