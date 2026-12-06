import pytest
from pydantic import ValidationError

from app.models import JobAd

def test_job_ad():
    job = JobAd(title="...", location="...", topics=["..."])
    assert job.salary_min is None
    assert job.salary_max is None
    assert job.remote is None
    assert job.remote_max_days_in_the_week is None
    assert job.level is None


def test_job_ad_with_salary():
    job = JobAd(title="...", location="...", salary_min=1000, salary_max=2000, topics=["..."], level="junior", remote=True, remote_max_days_in_the_week=2)
    assert job.salary_min == 1000
    assert job.salary_max == 2000
    assert job.remote is True
    assert job.remote_max_days_in_the_week == 2
    assert job.level == "junior"

def test_job_ad_with_invalid_remote_max_days_in_the_week():
    with pytest.raises(ValidationError):
        JobAd(title="...", location="...", topics=["..."], remote_max_days_in_the_week=9)


