from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from sitemap import router as sitemap_router
from robots import router as robots_router


app = FastAPI()


app.include_router(robots_router)
app.include_router(sitemap_router)

# Redirect apex domain to www
@app.middleware("http")
async def redirect_to_www(request: Request, call_next):
    host = request.headers.get("host", "").split(":")[0]

    # Only redirect the apex domain
    if host == "ruosystem.co.ke":
        url = request.url.replace(
            netloc=f"www.{host}",
            scheme="https"
        )
        return RedirectResponse(url=str(url), status_code=301)

    return await call_next(request)


app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={}
    )


@app.get("/about")
async def about(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="about.html",
        context={}
    )

@app.get("/services/pos-for-cosmetic-shops")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="posforcosmetic.html",
        context={}
    )


@app.get("/services/pos-for-mini-supermarkets")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="posforsupermarket.html",
        context={}
    )

@app.get("/services/stock-taking-services-for-cosmetic-shops")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="stocktaking.html",
        context={}
    )


@app.get("/services/pos-for-pharmacies-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="posforchemist.html",
        context={}
    )


@app.get("/services/stock-taking-services-for-retail-shops-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="retail_stocktaking.html",
        context={}
    )

@app.get("/services/pos-for-hardware-shops-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="posforhardwareshop.html",
        context={}
    )



@app.get("/services/bookshop-pos-system-in-kenya-for-stock-and-sales-management")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="posforbookshop.html",
        context={}
    )

@app.get("/blog/best-pos-system-for-retail-shops-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="bestpossystem.html",
        context={}
    )


@app.get("/blog")
async def blog(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="blog.html",
        context={}
    )


@app.get("/blog/inventory-management-system-for-retail-shops-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="inventorymanagement.html",
        context={}
    )


@app.get("/blog/how-much-does-a-pos-system-cost-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="poscostkenya.html",
        context={}
    )

@app.get("/blog/best-pos-for-minisupermarkets-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="bestpossupermarket.html",
        context={}
    )

@app.get("/blog/best-pos-for-beauty-shops-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="beautyshopblog.html",
        context={}
    )

@app.get("/blog/inventory-management-system-for-beauty-shops-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="inventorymanagmentbeauty.html",
        context={}
    )

@app.get("/blog/how-much-does-it-cost-to-start-a-cosmetic-shop-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="costofacosmetic.html",
        context={}
    )

@app.get("/blog/where-can-l-buy-cosmetic-products-in-wholesale-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="buyingcosmetics.html",
        context={}
    )

@app.get("/blog/how-much-does-pos-installation-cost-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="posinstallation.html",
        context={}
    )

@app.get("/blog/how-to-start-a-profitable-cosmetic-shop-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="startprofitablecosmetic.html",
        context={}
    )

@app.get("/blog/best-pos-system-for-small-shops-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="smallshoppos.html",
        context={}
    )

@app.get("/blog/can-you-use-a-pos-system-on-your-phone")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="posonphone.html",
        context={}
    )


@app.get("/blog/pos-vs-excel-for-retail-shops-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="posvsexcel.html",
        context={}
    )

@app.get("/blog/best-pos-system-for-multiple-shop-branches-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="multiplebranches.html",
        context={}
    )


@app.get("/blog/how-to-track-stock-and-sales-in-small-shop-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="stocksmall.html",
        context={}
    )

@app.get("/blog/pos-for-cosmetic-stores-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="posforcosmeticstore.html",
        context={}
    )

@app.get("/blog/christmas-stocking-guide-for-kenyan-shops")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="christmasstocking.html",
        context={}
    )
@app.get("/blog/cosmetic-shop-losing-money-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="cosmeticloosingmoney.html",
        context={}
    )

@app.get("/blog/how-a-pos-improves-customer-experience-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="posimprovecustomerexperience.html",
        context={}
    )

@app.get("/blog/7-must-know-metrics-for-retail-shops-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="metricsmustknow.html",
        context={}
    )

@app.get("/blog/what-does-a-pos-system-do-for-retail-shops-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="5jobsaposdoes.html",
        context={}
    )

@app.get("/blog/5-promotional-ideas-for-your-cosmetic-shop-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="promotionideas.html",
        context={}
    )

@app.get("/blog/why-small-shops-close-in-the-first-year-of-business-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="reasonforclosing.html",
        context={}
    )
@app.get("/blog/5-mistakes-to-avoid-when-buying-a-pos-system-for-your-cosmetic-shop-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="posmistakescosmetic.html",
        context={}
    )

@app.get("/blog/5-mistakes-to-avoid-when-buying-a-pos-system-for-your-hardware-shop-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="posmistakehardware.html",
        context={}
    )

@app.get("/blog/why-your-hardware-stocks-never-add-up-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="hardwarestocks.html",
        context={}
    )

@app.get("/blog/5-evidence-backed-ways-to-increase-sales-in-your-retail-shop-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="waystoincreasesales.html",
        context={}
    )

@app.get("/blog/challenges-facing-mini-supermarkets-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="mini-supermarket-challenges-kenya.html",
        context={}
    )

@app.get("/blog/what-hardware-do-you-need-to-run-a-pos-system-in-your-retail-shop-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="posrequirements.html",
        context={}
    )

@app.get("/blog/weighing-scale-barcode-scanner-for-retail-shops-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="sell-by-weight-pos-kenya.html",
        context={}
    )

@app.get("/blog/how-much-does-it-cost-to-start-a-hardware-shop-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="hardware-shop-startup-cost-kenya.html",
        context={}
    )

@app.get("/blog/how-your-sales-records-qualify-you-for-a-business-loan-in-kenya")
async def article(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="records_business_loan_kenya.html",
        context={}
    )
