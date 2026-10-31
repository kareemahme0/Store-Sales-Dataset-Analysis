# Store Sales Dataset Analysis

DEPI Data Analysis Track project. The project uses the supplied Superstore CSV and Power BI to explore sales by time, region, segment, product category/sub-category, and shipping mode.

## Repository contents
- `Store_Sales_Project_Documentation.pdf` — project planning, stakeholder analysis, proposed data model, UI/UX design, literature review, and acceptance checklist.
- `Store_Sales_Project_Documentation.docx` — editable documentation source.
- `Store_Sales_Project_Presentation.pdf` — presentation export (if included).
- `Store_Sales_Project_Presentation.pptx` — editable presentation.
- `analysis_profile.py` — reproducible dataset profiling script.
- `DAX_Measures.txt` — suggested measures for Power BI.
- `demo_video_script.md` — script and shot list for recording the actual Power BI demonstration.

## Dataset profile (supplied CSV snapshot)
- Rows: 9,800; columns: 18
- Distinct orders: 4,922; distinct customers: 793; distinct product names: 1,849
- Categories: 3; sub-categories: 17; regions: 4
- Sales sum: 2,261,536.78 (currency not specified by source)
- Missing Postal Code values: 11; fully duplicated rows: 0

## Important limitations
The supplied dataset does not include Profit, Quantity, Discount, or Cost. Do not publish profit, margin, units-sold, discount, or cost metrics unless verified additional data is provided. The source contains one flat table; any dimension tables described in the documentation are proposed model components and must be created and validated in Power BI.

## Power BI setup
1. Open Power BI Desktop.
2. Get Data → Text/CSV → select the supplied CSV.
3. Check date locale and data types in Power Query.
4. Create the measures in `DAX_Measures.txt`.
5. Build visuals and slicers as described in the documentation.
6. Validate totals against the source CSV before publishing.

## Team members
- Kareem Ahmed Abdel Moneim Abdel Mageed
- Ahmed Abdel Rabbo Hassan Abdel Rabbo
- Salah Mohamed Salah Ali
- Mahmoud Yasser Mahmoud Mohamed
