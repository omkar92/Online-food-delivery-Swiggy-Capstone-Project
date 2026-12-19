# Data Dictionary – Swiggy Restaurant Catalog

**Source table:** `restaurants_raw.csv`

| Table | Column | Meaning | Unit or Allowed Values | Owning Team | Data-Quality Risk |
|---|---|---|---|---|---|
| restaurants_raw | restaurant_id | Unique identifier assigned to a restaurant listing. | Integer; listing ID | Catalog Operations | Duplicate IDs could cause incorrect restaurant identification or double counting. |
| restaurants_raw | restaurant_name | Name of the restaurant. | Text | Catalog Operations | Similar or inconsistent names could make restaurant identification difficult. |
| restaurants_raw | city | City where the restaurant operates. | City name | Location Strategy Team | 24 distinct raw spellings, including Bombay/Mumbai and Bangalore/Bengaluru, can split city-level analysis. |
| restaurants_raw | cuisine | Main food category offered by the restaurant. | Cuisine name | Category Management | 21 distinct raw spellings, including North-Indian/North Indian and Fastfood/Fast Food, can split cuisine-level analysis. |
| restaurants_raw | price_for_two | Typical cost of food for two people. | INR | Pricing Strategy Team | 13 prices exceed INR 3,000 due to an extra zero being added. |
| restaurants_raw | rating | Average customer rating of the restaurant. | Numeric rating from 0 to 5 | Customer Experience Team | 109 blank ratings and 14 impossible ratings above 5 can distort rating analysis. |
| restaurants_raw | rating_count | Number of customer ratings received by a restaurant. | Non-negative integer count | Customer Experience Team | Low rating counts may make an average rating less representative of customer opinion. |
| restaurants_raw | monthly_orders | Number of orders received by a restaurant in one month. | Non-negative integer count | Business Analytics Team | 13 negative order values are impossible and can distort order-volume analysis. |
| restaurants_raw | is_chain | Indicates whether a restaurant belongs to a restaurant chain. | Yes/No | Catalog Operations | 89 non-standard values, including yes, Y, no and N, can cause incorrect chain classification. |

## Notes

- The raw dataset contains nine columns.
- Data-quality risks are identified from the original dataset after exact duplicate removal and before cleaning.
- The dataset is synthetic and does not represent actual Swiggy business records.
